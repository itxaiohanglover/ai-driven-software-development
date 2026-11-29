# 解答 8：为代码仓库构建RAG系统的完整流程

## RAG（检索增强生成）概述

RAG的核心思想：在生成回答之前，先从知识库中**检索**相关信息，将检索结果注入Prompt，再由模型生成回答。这解决了模型"不知道项目私有知识"的问题。

## 完整构建流程

```
代码仓库
    │
    ▼
① 文档切分（Chunking）
    │  产出：代码片段/文档片段
    ▼
② 向量化（Embedding）
    │  产出：向量（高维数值表示）
    ▼
③ 存储与索引（Indexing）
    │  产出：向量数据库中的索引
    ▼
④ 检索（Retrieval）
    │  产出：Top-K相关文档片段
    ▼
⑤ 重排（Reranking）
    │  产出：更精准的相关片段排名
    ▼
⑥ 增强生成（Augmented Generation）
      产出：带有项目上下文的代码生成
```

---

## ① 文档切分（Chunking）

### 代码文件的切分策略

不同于自然语言文档，代码有结构化的切分方式：

**按语法结构切分**（推荐）：
```python
# AST-based chunking
一个Chunk = 一个函数/类/模块

# 示例切分
Chunk 1: class UserService { ... }          # 完整类定义
Chunk 2:   async getUser(id) { ... }        # 完整方法
Chunk 3:   async createUser(data) { ... }   # 完整方法
Chunk 4: class AuthService { ... }          # 另一个类
```

**切分原则**：
| 原则 | 说明 |
|------|------|
| **语义完整性** | 一个函数/类不要被切到两个Chunk中 |
| **大小适当** | 每个Chunk 500-2000 Token |
| **重叠（Overlap）** | 相邻Chunk保留10-20%重叠（捕获边界上下文） |
| **元数据保留** | 每个Chunk附带：文件路径、函数名、类名、所在行号 |

**切分粒度权衡**：
```
细粒度（函数级）：
  + 检索更精确
  - 缺少上下文（不知道这个函数属于哪个类）
  - 需要更多Chunk

粗粒度（文件级）：
  + 上下文完整
  - 检索精度低（可能返回整个文件，包含大量无关代码）
```

### 文档文件的切分策略

```
README.md    → 按 ## 标题切分
API文档.md    → 按端点切分
架构文档.md   → 按章节切分
```

---

## ② 向量化（Embedding）

### 选择合适的Embedding模型

| 模型 | 适用场景 | 特点 |
|------|---------|------|
| text-embedding-3-small | 通用文本 | 性价比高 |
| CodeBERT | 代码 | 对代码语义理解好 |
| Voyage-code-2 | 代码 | 针对代码优化 |
| OpenAI text-embedding-3-large | 混合 | 高维度、效果好但贵 |

### 向量化过程

```python
# 伪代码
for chunk in chunks:
    chunk.embedding = embedding_model.encode(chunk.content)
    # embedding: [0.023, -0.145, 0.891, ..., 0.342] 
    # 维度通常: 768, 1024, 1536, 3072
```

### 代码的向量化特殊处理

```python
# 为了更好地检索代码，可以：
# 1. 同时对代码和文档字符串进行向量化
# 2. 使用代码专用的Embedding模型
# 3. 在向量化前对代码进行规范化（去除注释中的无关信息）
```

---

## ③ 存储与索引（Indexing）

### 向量数据库选择

| 数据库 | 适用场景 | 特点 |
|--------|---------|------|
| Chroma | 本地/小规模 | 开源、轻量 |
| Pinecone | 生产环境 | 全托管、高性能 |
| pgvector | PostgreSQL用户 | 与业务数据库统一 |
| Milvus | 大规模 | 分布式、高性能 |
| Qdrant | 中规模 | Rust实现、性能好 |

### 索引构建

```python
# 数据模型
{
  "id": "chunk_001",
  "content": "async getUser(id: number): Promise<User> { ... }",
  "embedding": [0.023, -0.145, ...],  # 向量
  "metadata": {
    "file_path": "src/services/userService.ts",
    "function_name": "getUser",
    "class_name": "UserService",
    "language": "typescript",
    "start_line": 45,
    "end_line": 67
  }
}
```

### 索引策略

- **稀疏索引**（关键词）：BM25 - 适合精确匹配（如函数名搜索）
- **稠密索引**（向量）：语义搜索 - 适合模糊查询（如"处理用户认证的代码"）
- **混合索引**（推荐）：BM25 + 向量，综合精确和语义

---

## ④ 检索（Retrieval）

### 检索流程

```
用户查询："如何修改订单退款逻辑？"
    ↓
① 查询向量化
    query_embedding = embed("如何修改订单退款逻辑？")
    ↓
② 向量相似度搜索
    计算 query_embedding 与所有Chunk的余弦相似度
    ↓
③ 返回Top-K
    相似度最高的 K 个Chunk（K通常=5-20）
```

### 检索策略优化

| 策略 | 说明 |
|------|------|
| **多查询检索** | 从多个角度生成查询，合并结果 |
| **父子文档** | 先检索小Chunk（精确），再返回所属的大Chunk（完整上下文） |
| **递归检索** | 先用简单查询找到可能区域，再在该区域内精细搜索 |
| **时间衰减** | 最近修改的代码权重更高（Bug修复场景） |

---

## ⑤ 重排（Reranking）

### 为什么需要重排

初始检索（基于向量相似度）可能不够精确：
- 向量相似度最高不代表"最相关"
- 可能需要考虑代码的调用关系、修改时间等因素

### 重排方法

```
初始检索结果（Top-20）
    ↓
重排模型（Cross-encoder）
    ├── 综合评分：语义相关性 × 代码结构关系 × 新鲜度
    ↓
重排后结果（Top-5）
```

**重排因素**：
1. **语义相关性**：查询和Chunk的实际语义匹配度
2. **结构关系**：该Chunk相关的文件是否也被检索到（依赖关系强化）
3. **新鲜度**：最近修改/创建的代码权重更高
4. **被引用频率**：被更多文件import的文件权重更高

---

## ⑥ 增强生成（Augmented Generation）

```python
# 最终Prompt组装
prompt = f"""
你是一个代码助手，基于以下项目上下文回答问题。

## 相关代码
{chunk_1_content}  # 来自 src/services/refundService.ts
{chunk_2_content}  # 来自 src/models/order.ts
{chunk_3_content}  # 来自 src/types/payment.ts

## 用户问题
{user_query}

## 请基于以上代码上下文回答
"""
```

---

## 完整系统架构

```
                    ┌─────────────────────┐
  Code Repository   │   离线索引 Pipeline   │
       │            │                      │
       ▼            │  代码 → 切分 → 嵌入    │
  Git Webhook ─────→│  → 向量数据库          │
       │            │                      │
       └────────────┴──────────────────────┘
                              │
                    ┌─────────▼──────────┐
   User Query       │  在线检索 Pipeline   │
       │            │                    │
       ▼            │  查询 → 嵌入 → 检索   │
  "如何修改..." ────→│  → 重排 → 注入Prompt  │
                    │  → LLM → 回答        │
                    └─────────────────────┘
```

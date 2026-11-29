# 参考资料 8：为代码仓库构建RAG系统

## 关键概念速查

### RAG（Retrieval-Augmented Generation）
检索增强生成：先从知识库检索相关信息，注入Prompt，再由模型生成回答。

### 六步流程
```
代码仓库 → 切分(Chunking) → 向量化(Embedding) → 索引(Indexing)
  → 检索(Retrieval) → 重排(Reranking) → 增强生成(Augmented Generation)
```

## 推荐阅读

- **Lewis et al.** — "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (2020, Facebook AI)
  - RAG概念的原始论文

- **LangChain** — "RAG Documentation"
  - LangChain的RAG实现教程和最佳实践
  - https://python.langchain.com/docs/tutorials/rag/

- **Pinecone** — "Vector Search Documentation"
  - 向量数据库选型和使用的指南

## 工具栈参考

| 阶段 | 工具选择 | 说明 |
|------|---------|------|
| 切分 | AST-based (tree-sitter) | 按语法结构切分 |
| 向量化 | Voyage-code-2 / text-embedding-3 | 代码专用的embedding |
| 索引 | Chroma / pgvector / Pinecone | 从小到大 |
| 检索 | 混合检索 (BM25 + 向量) | 精确+语义 |
| 重排 | Cross-encoder (Cohere) | 提升精确度 |

## 延伸思考

1. RAG系统是否可能成为每个项目的"标配"？
2. 代码RAG和文本RAG在哪些方面有本质不同？

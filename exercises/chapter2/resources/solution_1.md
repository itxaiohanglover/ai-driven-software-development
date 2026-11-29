# 参考资料 1：注意力机制（Attention）核心计算流程

## 关键概念速查

### 注意力机制（Attention Mechanism）
Transformer 架构的核心组件，使模型能动态关注输入序列中不同位置的信息。

### 核心公式
```
Attention(Q, K, V) = softmax(Q × K^T / √d_k) × V

Q (Query)  : "我正在找什么？"
K (Key)    : "我能提供什么？"
V (Value)  : "我的实际内容是什么？"
d_k        : Key向量的维度（用于缩放）
√d_k       : 防止点积过大导致梯度消失
```

### 多头注意力（Multi-Head Attention）
并行运行多个注意力"头"，每个头关注不同的方面（语法、语义、依赖关系等）。

## 推荐阅读

- **Ashish Vaswani et al.** — "Attention Is All You Need" (2017)
  - Transformer 架构的原始论文，定义了现代 LLM 的基础
  - 链接：https://arxiv.org/abs/1706.03762

- **Jay Alammar** — "The Illustrated Transformer"
  - 可视化解释 Transformer 和注意力机制的最佳入门材料
  - 链接：https://jalammar.github.io/illustrated-transformer/

- **Andrej Karpathy** — "Let's build GPT from scratch"
  - 从零实现 GPT 的视频教程，深入理解 Attention 的实现

## 代码中的注意力可视化

```
const user = await getUserById(id);
        ↑________________↑
        │                │
   注意力关注这里    也关注这里
   (函数调用)      (变量定义)

类似于：
  Q: "user 从哪里来？" → 找到 const user
  Q: "getUserById 做什么？" → 找到 async function getUserById
```

## 延伸思考

1. 注意力机制和程序员阅读代码时的"跳读"有什么异同？
2. 为什么代码中的长距离依赖（如import→使用）对理解特别重要？

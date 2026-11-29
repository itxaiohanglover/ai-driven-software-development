# 参考资料 10：无关信息对模型输出的注意力机制影响

## 关键概念速查

### 注意力稀释（Attention Dilution）
Softmax约束使得所有Token的注意力权重之和=1。无关信息多 → 每个相关Token分到的注意力少 → 信号弱化。

### 核心机制
```
场景A: 1000相关Token → 每个Token注意力充足
场景B: 1000相关 + 9000无关 → 相关Token注意力稀释到原来的1/10
→ 无关信息不是中性的，它在主动消耗注意力预算
```

## 推荐阅读

- **Attention Is All You Need** (Vaswani et al., 2017)
  - Softmax注意力机制的原始定义

- **Effective Approaches to Attention-based Neural Machine Translation** (Luong et al., 2015)
  - 不同注意力变体的对比研究

- **Stanford CS224N** — "NLP with Deep Learning" (Lecture: Attention)
  - Stanford NLP课程中关于注意力的详细讲解

## 信号衰减量化

```
假设模型有固定"注意力预算" = 1.0

情境1：1000个高度相关Token
  → 每个Token平均注意力 = 0.001 × 相关性权重
  → 信号强度正常

情境2：1000个相关 + 4000个无关Token
  → 每个相关Token平均注意力 = 0.0002 × 相关性权重
  → 信号强度下降到20%

效果：关键指令被"冲淡"，输出质量下降
```

## 延伸思考

1. 稀疏注意力（Sparse Attention）是否能缓解无关信息稀释问题？
2. "注意力预算"的概念是否暗示Prompt有最优长度？

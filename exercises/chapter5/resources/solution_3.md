# 参考资料 3："Lost in the Middle"问题

## 关键概念速查

### U型注意力曲线
```
注意力权重
    ↑ 高
    │  ╲
    │   ╲    ← 中间凹陷
    │    ╲  ╱
    │     ╲╱
    └─────────→ 上下文位置
    开头   中间   结尾
```

### 核心发现
- 开头20%：注意力高（首因效应）
- 中间60%：注意力低（容易被忽略）
- 结尾20%：注意力高（近因效应）

## 推荐阅读

- **Nelson F. Liu et al.** — "Lost in the Middle: How Language Models Use Long Contexts" (2023, Stanford)
  - 系统性证明Lost in the Middle现象的原始论文

- **Anthropic** — "Long Context Tips"
  - 关于如何有效利用长上下文的官方建议

- **Greg Kamradt** — "Needle In A Haystack" (2023)
  - 压力测试不同模型在长上下文中检索信息能力的实验

## 规避策略速查

| 策略 | 具体做法 |
|------|---------|
| 三明治布局 | 关键信息放开头和结尾 |
| 减少上下文 | 只放真正需要的信息 |
| 关键信息重复 | 在开头和结尾都提及关键约束 |
| 分块处理 | 大任务拆分为小任务 |
| Context Anchor | 固定锚点防止漂移 |

## 延伸思考

1. 未来模型架构（如状态空间模型）是否能根本解决Lost in the Middle？
2. 在解决之前，上下文工程能力是否成为AI编程的核心技能？

# 参考资料 5：ReAct vs Plan-Act模式

## 关键概念速查

### ReAct（Reasoning + Acting）
交替推理和行动：每步先想再做，根据反馈调整。

### Plan-Act（Planning + Acting）
先制定完整计划，再按计划执行。

## 推荐阅读

- **Yao et al.** — "ReAct: Synergizing Reasoning and Acting in Language Models" (2023)
  - ReAct模式的原始论文

- **Wang et al.** — "Plan-and-Solve Prompting" (2023)
  - Plan-Act模式的变体研究

- **Wei et al.** — "Chain-of-Thought Prompting" (2022)
  - 思维链是ReAct中"Reasoning"部分的理论基础

## 混合使用策略

```
宏观：Plan-Act
  项目级规划：分成几个模块、按什么顺序开发

微观：ReAct
  实现每个子任务时：思考→行动→观察→调整

实用判断：
  确定性任务 → Plan-Act
  探索性任务 → ReAct
  复杂项目 → 宏观Plan + 微观ReAct
```

## 延伸思考

1. 是否可能出现"Re-Plan"模式——执行中发现计划不行时自动重新规划？
2. 人类开发者在什么时候用ReAct思维，什么时候用Plan-Act思维？

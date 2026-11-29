# 参考资料 6：Context Anchor与上下文漂移

## 关键概念速查

### Context Anchor（上下文锚点）
在多轮AI对话中，故意设置的不可变、不可遗忘的上下文片段，用于保持核心信息一致性。

### Context Drift（上下文漂移）
长对话中，AI行为逐渐偏离最初目标和约束的现象。

### 漂移原因
```
1. 注意力衰减：上下文越长，早期信息注意力越低
2. 窗口截断：超长对话的早期内容被自动截断
3. 渐进偏离：每轮微小的偏差累积
4. 信息稀释：噪音和冗余稀释了关键信号
```

## 推荐阅读

- **Nelson F. Liu et al.** — "Lost in the Middle: How Language Models Use Long Contexts" (2023)
  - 斯坦福研究，首次系统证明了"中间迷失"现象

- **Anthropic** — "Long Context Window Tips"
  - 关于如何有效利用长上下文的官方指南

## Context Anchor的不同形式

| 形式 | 强度 | 示例 |
|------|------|------|
| 项目配置文件 | 最强 | .cursor/rules, CLAUDE.md |
| Prompt模板前缀 | 强 | 标准化的Prompt开头 |
| 对话置顶 | 中 | 关键信息不断提醒 |
| 会话摘要 | 弱 | 对话历史压缩 |

## 延伸思考

1. Context Anchor是否可能"锚"得太死——阻止了有益的上下文演化？
2. 如何设计可以自动更新的"活锚点"？

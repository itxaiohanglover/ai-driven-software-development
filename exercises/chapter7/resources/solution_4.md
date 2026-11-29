# 参考资料 4：ADR为什么强调"决策过程"

## 关键概念速查

### ADR（Architecture Decision Record）
记录架构决策及其推理过程的结构化文档。

### 为什么记录"过程"而非只记录"结果"
```
决策结果 → 告诉你做了什么
决策过程 → 告诉你为什么这样做 + 什么被拒绝 + 在什么条件下可能改变

结果有时效性（技术过时后意义不大）
过程长期有效（约束和权衡的思维是有价值的）
```

## 推荐阅读

- **Michael Nygard** — "Documenting Architecture Decisions" (2011)
  - ADR概念的原始博客文章

- **Joel Parker Henderson** — "ADR GitHub Organization"
  - ADR的模板、示例和工具集合
  - https://adr.github.io/

- **ThoughtWorks** — "Lightweight Architecture Decision Records"
  - ThoughtWorks技术雷达中关于ADR的推荐

## ADR模板

```markdown
# ADR-001: [标题]

## 状态
Proposed / Accepted / Deprecated / Superseded by ADR-XXX

## 背景
当时面临的约束和问题

## 决策
选择了什么

## 分析
为什么这样选择（过程！）

## 替代方案
被拒绝的方案及拒绝原因

## 后果
正负面影响
```

## 延伸思考

1. AI是否可以辅助撰写ADR——记录AI参与的决策过程？
2. ADR的粒度应该是多大？一个技术选型一个ADR？

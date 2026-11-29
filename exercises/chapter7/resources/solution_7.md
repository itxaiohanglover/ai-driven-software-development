# 参考资料 7：流程图、架构图、依赖图的认知差异

## 关键概念速查

| 图类型 | 回答的问题 | 关注维度 | 阅读顺序 |
|--------|-----------|---------|---------|
| 架构图 | 系统由哪些部分组成？ | 空间（静态结构） | 1st |
| 依赖图 | 各部分如何关联？ | 关系（耦合） | 2nd |
| 流程图 | 业务流程怎么走？ | 时间（顺序） | 3rd |

## 推荐阅读

- **Simon Brown** — "C4 Model for Software Architecture"
  - Context → Container → Component → Code
  - 最流行的架构可视化方法

- **Martin Fowler** — "Patterns of Enterprise Application Architecture"
  - 企业架构模式，很多包含图示

- **Mermaid.js** — "Diagramming Documentation"
  - 代码驱动的图表生成工具，适合与文档共存
  - https://mermaid.js.org/

## 三种图在AI编程中的角色

```
架构图 → 给AI提供"项目地图"（整体理解）
依赖图 → 给AI提供"影响分析"（修改边界）
流程图 → 给AI提供"业务逻辑"（行为理解）

好的图示 = AI友好的上下文 = 更准确的AI输出
```

## 延伸思考

1. AI是否可以自动从代码生成这三种图？
2. 在Prompt中，文字描述和图示哪种对AI更有效？

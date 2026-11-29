# 参考资料 5：Vibe Coding与Spec Coding的适用场景

## 关键概念速查

### Vibe Coding
直觉驱动的对话式编程，通过"感觉"和快速迭代来开发。

### Spec Coding
规格驱动的编程，通过精确规格约束AI输出。

## 推荐阅读

- **Andrej Karpathy** — "Vibe Coding" (2025)
  - Vibe Coding概念的提出者

- **Simon Brown** — "Software Architecture for Developers"
  - C4模型——架构可视化的方法，对Spec Coding中的规格描述有参考价值

- **Rich Hickey** — "Simple Made Easy" (2011, Talk)
  - Clojure作者关于"简单性"的经典演讲，与"Vibe Coding可能导致复杂性"的担忧相关

## 适用场景决策矩阵

```
需求类型
  ├── 模糊、探索性 → Vibe Coding
  │    例："我想试试做一个什么样的UI会好看"
  │
  ├── 明确、常规化 → Spec Coding
  │    例："实现符合RESTful规范的CRUD API"
  │
  ├── 复杂但不确定 → Vibe探索后转Spec
  │    例："设计一个新的支付流程" → 先Vibe原型 → Spec生产
  │
  └── 安全关键 → 必须Spec Coding
       例："医疗数据处理的合规代码"
```

## 延伸思考

1. Vibe和Spec是否可能在同一项目中动态切换？
2. 什么样的团队文化更适合Vibe Coding？

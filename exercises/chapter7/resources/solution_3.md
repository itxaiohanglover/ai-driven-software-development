# 参考资料 3：什么是Seam？它为什么重要？

## 关键概念速查

### Seam（接缝）
系统中可以独立修改某一部分而不影响其他部分的位置。

### Seam的类型
```
对象Seam（Object Seam）：通过依赖注入
链接Seam（Link Seam）：通过编译/构建时替换
预处理Seam（Preprocessing Seam）：通过条件编译
包Seam（Package Seam）：通过接口/抽象层
```

## 推荐阅读

- **Michael Feathers** — "Working Effectively with Legacy Code" (2004)
  - Seam概念的提出者，第4章专门讨论Seam的类型和应用

- **Martin Fowler** — "Refactoring: Improving the Design of Existing Code"
  - 重构技术的基础，许多重构手法本质上是在创建Seam

- **Robert C. Martin** — "Clean Architecture"
  - 关于通过抽象层创建Seam的架构原则

## 为什么AI时代Seam更重要

```
AI友好代码的特征 = 有清晰的Seam

原因：
1. Seam定义了"AI的安全边界"
2. Seam = AI可以安全修改的范围
3. AI生成的代码通过Seam接入现有系统
4. 测试时可以隔离AI生成的模块
```

## 延伸思考

1. 是否存在"Seam密度"的最佳值——太多Seam导致过度抽象？
2. AI能否自动识别代码中缺少Seam的地方并建议创建？

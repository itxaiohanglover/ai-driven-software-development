# 参考资料 3："工程资产决定AI输出质量"的分析

## 关键概念速查

### 工程资产（Engineering Assets）
项目中所有可被AI读取和利用的信息，包括：
- 代码结构和质量
- 文档完整性
- 规范定义
- 测试覆盖
- Git历史和PR讨论

### 公式
```
AI输出质量 ≈ f(模型能力, 工程资产质量)

模型能力 → 大家用的都一样
工程资产 → 每个项目不同，是竞争的差异化来源
```

## 推荐阅读

- **Grady Booch** — "Object-Oriented Analysis and Design with Applications"
  - 关于代码结构和模块化设计的经典著作

- **Michael Feathers** — "Working Effectively with Legacy Code" (2004)
  - 关于如何理解和改造缺乏文档和测试的遗留代码

- **Martin Fowler** — "Refactoring" (1999, 2018 2nd Edition)
  - 如何通过重构提升代码质量（从而间接提升AI的上下文质量）

## 工程资产投资优先级（AI视角）

```
1. 清晰的目录结构     → AI能快速定位
2. 完整的类型定义     → AI的"词汇表"
3. 一致的代码风格     → AI的模式学习
4. 好的测试用例       → AI的"活文档"
5. 项目规范文件       → AI的"行为准则"
6. README/架构文档    → AI的"项目地图"
```

## 延伸思考

1. 工程资产投资是否应该有"AI ROI"评估——投资文档的回报是AI生成代码质量的提升？
2. AI生成代码是否会反过来"污染"工程资产，形成恶性循环？

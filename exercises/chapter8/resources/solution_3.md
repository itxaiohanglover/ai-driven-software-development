# 参考资料 3：EDD（评估驱动开发）与TDD的区别

## 关键概念速查

### EDD流程
```
定义评估标准 → AI生成 → 自动评估 → 不通过 → AI修正 → 再评估
```

### TDD流程
```
写失败测试(RED) → 写最小代码(GREEN) → 重构(REFACTOR)
```

### 本质区别
```
TDD：测试驱动（Test-driven）
  验证：功能正确性
  范围：测试

EDD：评估驱动（Evaluation-driven）
  验证：功能 + 安全 + 性能 + 风格 + 可维护性
  范围：多维度评估
```

## 推荐阅读

- **Kent Beck** — "Test-Driven Development: By Example" (2002)
  - TDD的经典著作，理解TDD的核心思想

- **Google** — "Testing on the Toilet" (Blog Series)
  - Google的测试最佳实践系列

- **Microsoft** — "Evaluating AI-Generated Code" (Research)
  - 关于AI代码评估的研究

## EDD评估维度矩阵

| 维度 | 工具 | 反馈速度 |
|------|------|---------|
| 类型正确 | TypeScript, mypy | 秒级 |
| 代码风格 | ESLint, Prettier | 秒级 |
| 功能正确 | 单元测试 | 秒-分 |
| 安全 | Semgrep, SonarQube | 秒-分 |
| 性能 | 基准测试 | 分 |
| 可维护性 | 复杂度分析 | 秒 |

## 延伸思考

1. EDD是否会让"先写测试"这个TDD习惯变得不再必要？
2. EDD中的AI修正环节是否可以完全自动化？

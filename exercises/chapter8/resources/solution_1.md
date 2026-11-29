# 参考资料 1：AI代码质量基线与规则系统

## 关键概念速查

### AI代码质量基线
在不依赖人工审查的情况下，通过自动化手段确保AI代码达到的最低质量水平。

### 基线构成
```
AI代码质量基线 = 规则系统 + 类型检查 + 测试验证 + 安全扫描
```

## 推荐阅读

- **Google** — "Code Review Best Practices"
  - Google的代码评审标准和实践
  - https://google.github.io/eng-practices/review/

- **ESLint** — "ESLint Documentation"
  - JavaScript/TypeScript最流行的Lint工具

- **SonarQube** — "Quality Gates"
  - 代码质量门禁的概念和实践

## 规则系统的分层

```
第一层：编辑器（即时反馈，ms级）
  → 代码格式化、Lint提示

第二层：预提交（门禁，s级）
  → pre-commit hook → lint + typecheck

第三层：CI（强制，min级）
  → lint + test + security scan → block merge
```

## 延伸思考

1. AI生成代码是否需要"比人类写得更严格"的规则？
2. 规则太多是否会影响AI的创造性输出？

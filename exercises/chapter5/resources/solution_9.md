# 参考资料 9：.cursor/rules 文件设计

## 关键概念速查

### .cursor/rules
Cursor IDE中的项目级规则文件，定义了AI生成代码时必须遵循的规范。

### 规则的作用
1. 作为Context Anchor固定项目约束
2. 自动注入每次AI交互的上下文
3. 统一团队的AI使用规范

## 推荐阅读

- **Cursor** — "Rules for AI" (官方文档)
  - .cursor/rules的官方使用指南
  - https://docs.cursor.com/context/rules-for-ai

- **EditorConfig** — Specification
  - 跨编辑器代码风格配置标准
  - https://editorconfig.org/

- **ESLint** — "Custom Rule Tutorial"
  - 了解如何编写自定义代码规则

## 规则文件的组织建议

```
.cursor/
  rules              ← 主规则文件
  templates/         ← 代码模板（可选）
    component.md
    api-route.md

规则内容组织：
  1. 技术栈约束（不可变的基础）
  2. 代码风格（可自动化检查的）
  3. 目录结构（项目的空间组织）
  4. 命名规范（团队约定）
  5. 安全要求（不可妥协的底线）
```

## 延伸思考

1. .cursor/rules 是否可能演化为"AI编程的项目宪法"？
2. 规则是"越多越好"还是"少而精"？

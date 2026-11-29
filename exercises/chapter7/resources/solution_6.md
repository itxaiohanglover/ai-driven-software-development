# 参考资料 6：README与Wiki的信息边界

## 关键概念速查

### README
- 面向：新加入者（外部）
- 内容：项目是什么、怎么开始、技术栈、项目结构
- 原则：5分钟可上手
- 大小：<500行

### Wiki
- 面向：团队成员（内部）
- 内容：开发环境配置、FAQ、Sprint回顾、编码规范
- 原则：持续更新、按主题组织
- 大小：不限

## 推荐阅读

- **GitHub** — "About READMEs"
  - GitHub关于README的官方最佳实践

- **Danny Guo** — "Make a README"
  - 编写高质量README的实用指南

- **Atlassian** — "Confluence Best Practices"
  - Wiki使用的最佳实践（可用于任何Wiki系统）

## 内容归属判断

```
这个信息 → 应该放在哪？

问自己：
1. 完全不了解项目的人第一个想看的？ → README
2. 在项目整个生命周期内都有效？ → README
3. 只有团队内部某角色需要？ → Wiki
4. 会随着日常开发快速过时？ → Wiki
5. 是一个问题的解决方案？ → Wiki FAQ
6. 需要被AI作为"项目规则"读取？ → README + .cursor/rules
```

## 延伸思考

1. AI是否应该同时读取README和Wiki来理解项目？
2. "文档过多"是否和"没有文档"一样有害？

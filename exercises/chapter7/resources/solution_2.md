# 参考资料 2：README、Wiki、ADR、Runbook的作用

## 关键概念速查

| 文档 | 回答的问题 | 更新频率 |
|------|-----------|---------|
| README | 这是什么？怎么开始？ | 低（随版本） |
| Wiki | 各种事情怎么做？ | 高（随日常） |
| ADR | 为什么做这个决定？ | 按需 |
| Runbook | 出问题怎么处理？ | 随时更新 |

## 推荐阅读

- **Michael Nygard** — "Documenting Architecture Decisions" (2011)
  - ADR概念的提出者，介绍了为什么和如何记录架构决策

- **Write the Docs** — "Documentation Guide"
  - 技术文档写作的社区资源
  - https://www.writethedocs.org/guide/

- **Google** — "Technical Writing Courses"
  - Google的技术写作免费课程
  - https://developers.google.com/tech-writing

## 四种文档的上手四问

```
我想了解这个项目 → 应该读什么？
  README → "项目是什么，如何启动"

我想知道怎么做某事 → 应该读什么？
  Wiki → "如何在本地设置开发环境"

我想知道为什么这样设计 → 应该读什么？
  ADR → "ADR-003: 为什么用PostgreSQL"

生产环境出了问题 → 应该读什么？
  Runbook → "数据库连接超时的处理流程"
```

## 延伸思考

1. AI时代，哪些文档可以被AI自动生成和更新？
2. 文档之间存在重复信息，是否需要"单一信息源"原则？

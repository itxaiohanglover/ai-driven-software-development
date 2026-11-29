# 参考资料 4：简单项目技术文档结构设计

## 关键概念速查

### 技术文档的组成

| 文档 | 回答的问题 | 读者 |
|------|-----------|------|
| README.md | 这是什么？怎么开始？ | 所有人 |
| tech-stack.md | 用了什么技术？为什么？ | 开发者 |
| architecture.md | 系统怎么组织的？ | 开发者 |
| data-model.md | 数据怎么存的？ | 后端/数据库 |
| api.md | 有哪些接口？ | 前后端 |
| conventions.md | 代码怎么写？ | 开发者 |
| deployment.md | 怎么部署？ | 运维/DevOps |

## 推荐阅读

- **arc42** — "arc42 Template for Architecture Documentation"
  - 一个成熟的架构文档模板体系
  - 链接：https://arc42.org/

- **C4 Model** — "The C4 Model for Visualising Software Architecture" (Simon Brown)
  - Context → Container → Component → Code 四层架构可视化方法

- **Swagger/OpenAPI** — "OpenAPI Specification"
  - API文档的标准格式

## 文档结构设计原则

```
1. 金字塔原则：概述 → 核心 → 细节
2. 每个文档一页原则：单个文件不超过500行
3. 代码就近原则：文档应尽量和代码在同一仓库
4. 自动生成原则：能自动生成的不手写（API文档→Swagger，Schema→Prisma）
5. AI可消费原则：结构清晰，便于AI解析和引用
```

## 延伸思考

1. AI能读代码，那文档的价值是否被削弱了？
2. 如何在"文档够用"和"文档过多"之间找到平衡？

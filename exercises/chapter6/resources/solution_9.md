# 参考资料 9：多智能体协作流程设计（Web项目）

## 关键概念速查

### 五Agent架构
```
Orchestrator Agent — 编排与协调
Frontend Agent     — React + TypeScript
Backend Agent      — Node.js + Express
Database Agent     — PostgreSQL + Prisma
Test Agent         — Vitest + Supertest
```

### 协作流程四阶段
```
阶段一：需求分析与接口对齐 → 契约定义
阶段二：并行开发 → 各Agent独立工作
阶段三：集成与验证 → 契约检查+测试
阶段四：冲突解决 → 检测→分析→决策→修复
```

## 推荐阅读

- **Microsoft** — "AutoGen: Multi-Agent Conversation Framework"
  - 微软的多Agent框架，支持代码生成协作

- **ChatDev** — "Communicative Agents for Software Development" (2023)
  - 多Agent协作开发软件的学术研究

- **MetaGPT** — "Meta Programming for Multi-Agent Collaboration" (2023)
  - 多Agent协作的SOP驱动方法

## 接口契约模板

```yaml
contract: BookAPI
version: 1.0
agreed_by: [Frontend, Backend, Orchestrator]

endpoints:
  GET /api/books:
    response: { data: Book[], total: number }
    
types:
  Book:
    id: string
    title: string
    author: string
    price: Decimal
```

## 延伸思考

1. 多Agent之间的"契约"如何自动验证？
2. 当Agent数量增加时，通信开销是否会呈指数增长？

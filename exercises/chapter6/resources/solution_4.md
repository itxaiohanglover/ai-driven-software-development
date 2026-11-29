# 参考资料 4：多智能体架构的适用场景

## 关键概念速查

### 什么时候用多智能体
```
1. 任务可以自然分解为独立子问题
2. 不同子问题需要不同的专业知识
3. 单Agent上下文会过长
4. 任务需要并行处理多个方面
```

### 多智能体的优势
- 专业化：每个Agent专注一个领域
- 并行化：独立任务同时执行
- 上下文隔离：每个Agent上下文可控
- 错误隔离：一个Agent出错不影响整体
- 可组合：灵活增减Agent数量

## 推荐阅读

- **Microsoft Research** — "AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation" (2024)
  - 微软的多Agent框架论文

- **Anthropic** — "Building Effective Agents"
  - 包含多Agent设计的模式和建议

- **CrewAI** — "Multi-Agent Framework Documentation"
  - 开源多Agent框架

## 多Agent协作模式

| 模式 | 结构 | 适用场景 |
|------|------|---------|
| 主从模式 | 1个Orchestrator + N个执行Agent | 任务可分解、需要协调 |
| 辩论模式 | 多个Agent独立输出 → 综合 | 需要多个视角的审查 |
| 层级模式 | 战略Agent → 战术Agent → 执行Agent | 复杂多层任务 |
| 管道模式 | A → B → C 串联 | 线性流程的任务 |

## 延伸思考

1. 多Agent系统中，"Agent之间的沟通"应该用什么格式？
2. 多少个Agent是太多了——协调成本超过收益的临界点在哪？

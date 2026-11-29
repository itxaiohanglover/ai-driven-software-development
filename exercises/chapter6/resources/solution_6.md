# 参考资料 6：记忆系统是智能体能力的关键

## 关键概念速查

### 为什么记忆是关键
- 没有记忆的Agent = 每次对话从零开始
- 无法积累项目知识
- 无法从错误中学习
- 无法跨会话推进任务
- 无法适应开发者偏好

### 两级记忆模型
```
短期记忆（Working Memory）
  - 当前会话的对话历史
  - 刚执行的操作和结果
  - 当前任务状态
  
长期记忆（Long-term Memory）
  - 项目知识和架构
  - 用户偏好和习惯
  - 历史决策和经验
  - 代码规范
```

## 推荐阅读

- **Joon Sung Park et al.** — "Generative Agents: Interactive Simulacra of Human Behavior" (2023, Stanford)
  - 使用记忆系统创建可信AI Agent的经典研究

- **MemGPT** — "Towards LLMs as Operating Systems" (2023, Berkeley)
  - 将LLM设计为有记忆管理操作系统的研究

- **LangChain** — "Memory Documentation"
  - LangChain中记忆系统的实现

## 记忆能力等级

| 级别 | 描述 | 代表系统 |
|------|------|---------|
| L0 | 无记忆 | 基础Chat |
| L1 | 会话级短期记忆 | ChatGPT |
| L2 | 跨会话记忆 | Cursor, Claude Code |
| L3 | 结构化长期记忆 | 项目配置式记忆 |
| L4 | 自适应记忆 | 未来方向 |

## 延伸思考

1. 记忆的"遗忘"机制是否和"记住"同样重要？
2. Agent的记忆隐私和安全如何保障？

# 参考资料 1：智能体四大核心组件

## 关键概念速查

### Agent = Brain + Perception + Action + Memory

| 组件 | 角色 | 类比 |
|------|------|------|
| Brain | 推理和决策 | 大脑 |
| Perception | 感知环境 | 感官 |
| Action | 执行操作 | 手脚 |
| Memory | 存储和检索 | 记忆 |

### Agent循环
```
Observe → Think → Act → Observe → Think → Act → ...
(Perception) (Brain) (Action)
                  ↕
              (Memory)
```

## 推荐阅读

- **Lilian Weng** — "LLM Powered Autonomous Agents" (2023, Lil'Log)
  - 关于LLM Agent架构的系统性综述
  - 包含Memory、Planning、Tool Use等核心组件

- **Anthropic** — "Tool Use Documentation"
  - Claude的Action/Tool调用机制

- **Google DeepMind** — "A Generalist Agent" (Gato, 2022)
  - 通用Agent的概念和实现

## Agent架构的变体

```
单Agent架构：
  LLM + Tools + Memory → 完成所有任务

多Agent架构：
  Agent A (专业A) + Agent B (专业B) + Orchestrator → 协作完成

分层Agent架构：
  L1: 战略Agent → 规划
  L2: 战术Agent → 拆解
  L3: 执行Agent → 实现
```

## 延伸思考

1. Agent的"自主性"程度应该由什么决定？
2. 四大组件中，哪一个在2026年的技术上发展最不成熟？

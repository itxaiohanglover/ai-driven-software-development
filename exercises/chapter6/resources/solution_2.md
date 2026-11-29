# 参考资料 2：为什么"LLM ≠ Agent"

## 关键概念速查

### LLM
- 纯推理引擎：接收文本 → 输出文本
- 无状态：每次调用独立
- 无工具：不能操作环境
- 被动：等待调用

### Agent
- 完整系统：LLM + 工具 + 记忆 + 执行循环
- 有状态：跨步骤保持上下文
- 有工具：可操作文件系统、执行命令
- 主动：自主推进任务

## 推荐阅读

- **Andrew Ng** — "Agentic Design Patterns" (2024)
  - 关于Agent设计的四种模式（Reflection、Tool Use、Planning、Multi-agent）

- **Yohei Nakajima** — "BabyAGI" (2023, GitHub)
  - 一个极简的自主Agent实现，展示了Agent = LLM + Loop的本质

- **Significant Gravitas** — "AutoGPT" (2023, GitHub)
  - 引发广泛关注的自主Agent项目

- **Anthropic** — "Building Effective Agents" (2024)
  - 关于Agent设计的最佳实践和工作流模式

## LLM → Agent 的增强路径

```
LLM
  + Tool Use → 可以操作环境
  + Memory → 可以跨步骤保持上下文
  + Planning → 可以自主拆解任务
  + Error Recovery → 可以从失败中恢复
  = Agent
```

## 延伸思考

1. 是否所有LLM应用都应该加Agent层？什么场景下纯LLM更好？
2. Agent的复杂度是否有一个"最佳甜点"——太简单不够聪明，太复杂不够可靠？

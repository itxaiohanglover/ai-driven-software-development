# 参考资料 3：MCP、Hooks和Plugins的差异

## 关键概念速查

| 机制 | 定义 | 耦合度 | 复用性 |
|------|------|--------|--------|
| Plugins | IDE内部深度集成 | 高 | 低 |
| Hooks | 事件触发的脚本 | 中 | 中 |
| MCP | AI与工具的标准协议 | 低 | 高 |

## 推荐阅读

- **Anthropic** — "Model Context Protocol (MCP) Specification"
  - MCP的官方规范和文档
  - https://modelcontextprotocol.io/

- **VS Code** — "Extension API"
  - 最成熟的IDE插件系统文档

- **Git** — "Git Hooks Documentation"
  - 事件钩子系统的经典实现

## MCP架构详解

```
┌──────────┐     MCP Protocol     ┌──────────────┐
│          │ ←─── 工具列表 ←───    │              │
│  AI      │ ←─── 工具调用 ───→   │  MCP Server  │
│  Core    │ ←─── 执行结果 ←───    │              │
│          │                      └──────┬───────┘
└──────────┘                             │
                                    ┌────┴────┐
                                    │ 外部系统 │
                                    └─────────┘
```

## 延伸思考

1. MCP能否成为AI工具生态的"USB标准"——统一的连接接口？
2. 如果MCP成为标准，传统的Plugins系统会如何演变？

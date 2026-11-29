# 参考资料 5：MCP协议在AI工具链中的作用

## 关键概念速查

### MCP（Model Context Protocol）
Anthropic提出的开放协议，定义AI与外部工具/数据源的标准化通信接口。

### MCP = AI工具链的"USB标准"
```
USB → 任何设备都能连接到计算机
MCP → 任何工具都能被AI模型使用

HTTP → Web的通信标准
MCP  → AI与工具的通信标准
```

## 推荐阅读

- **Anthropic** — "Model Context Protocol" (Official)
  - 官方介绍、规范和SDK
  - https://modelcontextprotocol.io/

- **Anthropic** — "Introducing the Model Context Protocol" (2024)
  - MCP发布的官方博客

- **MCP GitHub** — "MCP Servers Repository"
  - 开源社区维护的MCP Server列表

## MCP解决的问题

```
问题1：每个AI工具都要为每个外部服务写专用适配器
  → MCP：统一协议，一次编写，到处使用

问题2：AI无法发现可用的工具
  → MCP：动态工具发现，AI自动了解可用能力

问题3：AI直接访问外部系统的安全风险
  → MCP：清晰的安全边界，权限可控

问题4：工具生态碎片化
  → MCP：跨平台互操作，生态互通
```

## 延伸思考

1. MCP会是暂时的过渡方案还是长期的基础设施？
2. 如果所有AI都通过MCP调用工具，安全审计如何做？

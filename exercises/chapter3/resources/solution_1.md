# 参考资料 1：传统SDLC与AI闭环生命周期的差异

## 关键概念速查

### 传统SDLC（Software Development Life Cycle）
```
瀑布模型：需求 → 设计 → 编码 → 测试 → 部署 → 维护
敏捷模型：Sprint循环（但仍以"人写代码"为核心）
```

### AI闭环生命周期
```
Intent（意图）→ Generate（生成）→ Review（审查）→ Refine（精炼）
    ↑____________________________________________________|
```

## 推荐阅读

- **Winston Royce** — "Managing the Development of Large Software Systems" (1970)
  - 瀑布模型的原始论文，理解"传统SDLC"的起源

- **Manifesto for Agile Software Development** (2001)
  - 敏捷宣言，理解"快速反馈"原则是AI闭环的先驱思想
  - 链接：https://agilemanifesto.org/

- **David Farley** — "Modern Software Engineering" (2021)
  - 关于持续交付和快速反馈的现代软件工程实践

## 关键变化对比

| 对比维度 | 传统SDLC | AI闭环 |
|---------|---------|--------|
| 核心活动 | 编码 | 意图表达+审查 |
| 瓶颈位置 | 编码速度 | 验证速度 |
| 反馈周期 | 周-月 | 分钟-小时 |
| 变更成本 | 随阶段递增 | 基本恒定 |
| 质量保障 | 阶段评审 | 持续验证 |

## 延伸思考

1. 当反馈循环缩短到分钟级时，传统的"需求冻结"概念是否仍然有意义？
2. AI闭环中，测试的角色发生了什么变化？

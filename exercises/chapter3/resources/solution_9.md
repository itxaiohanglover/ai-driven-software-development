# 参考资料 9：DORA指标与AI可信指标

## 关键概念速查

### DORA四大指标
```
Deployment Frequency (DF)    部署频率
Lead Time for Changes (LT)   变更前置时间
Change Failure Rate (CFR)    变更失败率
Time to Restore Service (MTTR) 故障恢复时间
```

### AI可信指标
```
AI代码采纳率        AI生成代码被直接采用的比例
AI代码缺陷率        AI代码引入的缺陷/千行
AI代码安全违规率    AI代码的安全扫描违规
审查通过率          AI代码首次审查通过的比例
生成一致性          同规格多次生成的差异度
上下文保真度        多轮生成维持规范一致性的能力
```

## 推荐阅读

- **Nicole Forsgren et al.** — "Accelerate: The Science of Lean Software and DevOps" (2018)
  - DORA指标的权威来源

- **Google Cloud** — "DORA DevOps Quick Check"
  - 在线评估团队的DORA水平

- **State of DevOps Report** (年度报告)
  - DORA年度调查，了解行业基准数据

## DORA能力分级

| 级别 | DF | LT | CFR | MTTR |
|------|-----|-----|-----|------|
| Elite | 按需 | <1h | 0-5% | <1h |
| High | 日-周 | 1d-1w | 5-10% | <1d |
| Medium | 周-月 | 1w-1m | 10-15% | <1w |
| Low | >月 | >1m | >15% | >1w |

## 延伸思考

1. DORA指标在AI辅助开发中是否需要调整？（如部署频率大幅增加时的风险评估）
2. AI可信指标能否成为行业标准的一部分？

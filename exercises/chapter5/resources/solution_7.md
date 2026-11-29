# 参考资料 7：KV Cache的作用与成本结构改变

## 关键概念速查

### KV Cache（Key-Value Cache）
Transformer推理时的优化技术：缓存已经计算的Key和Value矩阵，避免重复计算历史Token。

### 时间复杂度
```
无KV Cache：O(n²) — 每次生成都重新计算所有历史
有KV Cache：O(n)  — 每次只计算当前Token
```

## 推荐阅读

- **Anthropic** — "Prompt Caching" (官方文档)
  - Claude的Prompt缓存功能介绍和使用指南

- **OpenAI** — "Prompt Caching with GPT" (官方文档)
  - GPT的Prompt缓存机制

- **Lilian Weng** — "How to Speed Up Transformer Inference" (2023)
  - KV Cache及其他推理优化技术的技术综述

## 缓存命中率优化

```
提高缓存命中率的方法：
1. 固定前缀：稳定不变的内容放前面
2. 避免频繁修改：固定部分的微小修改导致缓存失效
3. 静态系统提示：项目规则使用静态文件
4. 长会话利用：在同一会话中完成相关任务
```

## 延伸思考

1. KV Cache的"固定前缀"设计是否影响了Prompt的表达方式？
2. 缓存命中带来的成本节省是否能改变AI编程的工作方式？

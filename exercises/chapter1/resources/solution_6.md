# 参考资料 6：Vibe Coding 的定义与核心闭环

## 关键概念速查

### Vibe Coding（"感觉编程"/"氛围编程"）

Vibe Coding 是由 Andrej Karpathy 在 2025 年提出的术语，描述一种全新的编程方式：

> "Vibe Coding is when you fully lean into the vibes, embrace the exponentials, and forget that the code even exists."
> — Andrej Karpathy

**核心特征**：
- 不以精确编程语言为基础
- 通过与AI的对话"感觉"来驱动
- 快速生成→运行→反馈→再生成的循环
- 开发者更像是"导演"而非"工人"

### Vibe vs Spec

| 维度 | Vibe Coding | Spec Coding |
|------|-------------|-------------|
| 驱动方式 | 直觉和感觉 | 精确的规格文档 |
| 适合阶段 | 探索、原型、个人项目 | 生产、大型团队、关键系统 |
| 文档需求 | 很少 | 需要详细Spec |
| 输出变化 | 每次可能不同 | 相对一致 |
| 核心活动 | 对话→运行→感受→再对话 | 写Spec→生成→验证→修正 |

## 推荐阅读

- **Andrej Karpathy** — "Vibe Coding" (2025, X/Twitter)
  - Karpathy 首次提出"Vibe Coding"概念的原始推文和讨论

- **Simon Willison** — "Things we learned about LLMs in 2024"
  - 关于 LLM 在开发中实际应用的年度总结

- **Geoffrey Litt** — "Malleable Software in the Age of LLMs" (2023)
  - 讨论 LLM 时代软件的"可塑性"——软件可以像黏土一样被重塑

## Vibe Coding 的闭环流程图

```
┌────────────────────────────────────────────────┐
│                Vibe Coding 循环                 │
│                                                │
│  ① 描述意图                                     │
│  "我想要一个带搜索的博客，风格简约"               │
│       │                                        │
│       ▼                                        │
│  ② AI生成                                      │
│  生成完整的前端代码 + 样式                       │
│       │                                        │
│       ▼                                        │
│  ③ 运行查看                                     │
│  在浏览器中实际看到效果                           │
│       │                                        │
│       ▼                                        │
│  ④ 感受反馈                                     │
│  "搜索框太大了，颜色不够暖"                       │
│       │                                        │
│       ▼                                        │
│  ⑤ AI再生成                                    │
│  调整搜索框大小和配色方案                         │
│       │                                        │
│       └──→ 回到③，直到"感觉对了"                 │
│                                                │
└────────────────────────────────────────────────┘
```

## Vibe Coding 为什么可能有效

1. **承认代码是一种"猜测"**：在传统编程中，我们写好代码然后运行才知道效果。Vibe Coding 通过快速迭代来加速这个"猜测→验证"循环
2. **降低"程序员自我"的阻碍**：人们不容易对自己不写的代码产生"这是我的宝贝"的心态，更容易接受修改和抛弃
3. **拥抱非确定性**：与其对抗AI的非确定性，Vibe Coding 将其作为特性（多样性 = 更多可能性）

## 延伸思考

1. Vibe Coding 是否会催生一种新的开发者角色——"Vibe 设计师"？
2. Vibe Coding 是否只适合前端/UI开发，对后端逻辑的效果如何？
3. 当"感觉对了"但代码质量很差时，应该如何处理这种张力？

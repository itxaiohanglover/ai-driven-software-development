# 参考资料 2：Token数量与AI编程成本/性能

## 关键概念速查

### Token
大语言模型处理文本的最小语义单位。不是字符，不是单词，而是模型词汇表中的索引。

### Token化示例
```
英文："Hello World" → ["Hello", " World"] → 2 Tokens
中文："你好世界" → ["你好", "世界"] → 2-3 Tokens
代码："const x = 1;" → ["const", " x", " =", " 1", ";"] → 5 Tokens
```

### Token成本模型（以Claude API为例，2025年）
```
输入Token：$3/M  (每百万Token 3美元)
输出Token：$15/M (每百万Token 15美元)
缓存命中输入：$0.30/M

典型一次编程对话：
  输入：20K Token → $0.06
  输出：3K Token → $0.045
  单次：≈ $0.10
  每天50次 × 20天 = $100/月

团队10人：$1000/月
年化：$12,000/年（在Token上的花费）
```

## 推荐阅读

- **OpenAI** — "Tokenizer Tool"
  - 在线工具，可视化查看文本被如何Token化
  - 链接：https://platform.openai.com/tokenizer

- **Anthropic** — "Prompt Caching Guide"
  - 了解如何通过缓存降低Token成本
  - 链接：https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching

- **Sasha Rush** — "The Annotated Transformer"
  - 深入理解 Token 化在 Transformer 中的位置和作用

## 代码语言的Token效率

| 语言 | 表达相同逻辑的平均Token数 | 相对效率 |
|------|--------------------------|---------|
| Python | ~40 Token | 基准 |
| Java | ~70 Token | 1.75× |
| TypeScript | ~50 Token | 1.25× |
| Go | ~35 Token | 0.88× |

## 延伸思考

1. 未来是否会出现"Token友好"的编程语言设计？
2. 提示缓存（Prompt Caching）在多大程度上改变了成本结构？

# 参考资料 2：代码vs自然语言的Token消耗分析

## 关键概念速查

### 为什么代码Token消耗高
1. 符号密集：每个括号、分号、运算符都是独立Token
2. 空格/缩进：占用额外Token
3. 类型标注：冗余的结构性语法
4. 长命名：描述性强但Token多的命名

### Token与代码可读性的矛盾
```
好的工程命名 → 清晰 → Token多 → 成本高
差的命名 → Token少 → 不清晰 → AI理解差

解决思路：不牺牲源代码命名，而是在Prompt中做上下文压缩
```

## 推荐阅读

- **OpenAI** — "Tokenizer"
  - 在线工具，查看文本的Token化结果
  - https://platform.openai.com/tokenizer

- **Sennrich et al.** — "Neural Machine Translation of Rare Words with Subword Units" (2016)
  - BPE（Byte Pair Encoding）Token化方法的开创论文

## Token压缩技巧

| 技巧 | 示例 | 节省 |
|------|------|------|
| Skeleton Code | 完整函数 → 签名+注释骨架 | ~70% |
| 摘要替代 | 完整文档 → 关键接口描述 | ~80% |
| 去除非必要注释 | "// TODO: fix this" → 删除 | ~10% |
| 文件树替代列表 | `ls -R` → `tree -L 2` | ~50% |

## 延伸思考

1. 是否会出现"Token友好"的编程语言设计——语义相同但Token更少？
2. Token成本下降后，"全量上下文"是否会成为更优策略？

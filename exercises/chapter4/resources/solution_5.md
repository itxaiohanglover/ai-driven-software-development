# 参考资料 5：未使用Git时AI修改代码的不可逆风险

## 关键概念速查

### Git的核心价值
版本控制 = 时间机器 = 可回溯 + 可比较 + 可回滚

### AI编程中Git的重要性
```
手动编程时代：
  人写代码 → 慢 → 人有记忆 → 记得改了什么

AI编程时代：
  AI写代码 → 快 → 人看不到过程 → 不记得AI改了什么
  → Git是唯一的"记忆"
```

## 推荐阅读

- **Scott Chacon & Ben Straub** — "Pro Git" (免费在线)
  - Git的权威教程
  - 链接：https://git-scm.com/book/

- **GitHub** — "GitHub Flow"
  - GitHub推荐的分支工作流，适合AI编程的迭代节奏

- **Conventional Commits** — Specification
  - 标准化的提交信息格式
  - 链接：https://www.conventionalcommits.org/

## AI编程Git工作流

```bash
# AI编程最佳实践：每次AI操作后提交

# 开始前
git checkout -b feature/ai-refactor

# AI生成代码后
git diff                    # 审查所有变更
npm test                    # 运行测试
git add -p                  # 分批暂存（审慎）
git commit -m "AI: refactor payment service"

# 重复：每轮AI操作 → 审查 → 提交

# 完成后
git rebase -i main          # 整理提交历史
```

## 延伸思考

1. 是否需要"AI专属"的版本控制模式（如自动提交每次AI操作）？
2. 版本控制在"AI生成即部署"的极端场景中是否仍然适用？

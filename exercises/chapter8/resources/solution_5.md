# 参考资料 5：回滚式调试的核心思想

## 关键概念速查

### 回滚式调试
当AI修改引入Bug时，回滚到最近正常版本，换一种方式重新让AI修改——而非在错误基础上打补丁。

### 核心思想
```
Bug → 回滚到正常版本 → 分析为什么出错 → 改进Prompt → 重新生成
而不是：
Bug → 分析Bug → 修复Bug → 可能引入新Bug → 再修复...
```

## 推荐阅读

- **Michael Feathers** — "Working Effectively with Legacy Code"
  - 回滚和还原的安全实践

- **Julia Evans** — "git rebase: what can go wrong?" (Blog)
  - Git回滚操作的实用指南

- **Google SRE** — "Site Reliability Engineering" (Chapter: Managing Incidents)
  - 事件管理中的"回滚优先"原则

## 回滚决策矩阵

```
发现Bug → 判断：

修复 < 5行代码？ → 直接修复
修复 > 5行 + 涉及多文件？ → 考虑回滚
同一区域已被AI修改3次以上？ → 一定回滚
错误原因明显是Prompt/上下文问题？ → 回滚+改进Prompt
```

## 延伸思考

1. "重新生成比修复快"这个假设在什么情况下不成立？
2. 是否应该自动化回滚决策——“连续N次修复失败后自动回滚"？

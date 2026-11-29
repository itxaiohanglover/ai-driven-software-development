# 参考资料 1：大型项目跨模块Bug的上下文筛选策略

## 关键概念速查

### 上下文筛选漏斗
```
全部文件(100+) → 影响域分析(15-30) → 核心依赖链(5-10) → 精准引用(3-5)
```

### P0/P1/P2优先级
```
P0 (必读)：报错所在文件 + 直接调用者 + 直接被调用者
P1 (应读)：相关数据结构 + 接口定义 + 紧耦合模块
P2 (可选)：相关测试文件 + 文档 + 最近修改文件
```

## 推荐阅读

- **Michael Feathers** — "Working Effectively with Legacy Code"
  - 如何在缺乏文档的大型代码库中定位和理解代码

- **Adam Tornhill** — "Your Code as a Crime Scene" (2015)
  - 使用代码分析技术（热点分析、变更频率）定位关键代码区域

- **Diomidis Spinellis** — "Code Reading: The Open Source Perspective" (2003)
  - 系统化阅读和理解大型代码库的方法论

## 快速定位工具

```bash
# 1. 追踪调用链
git grep "functionName"           # 找到函数的所有引用

# 2. 找到最近修改的文件
git log --since="2 weeks ago" --name-only --pretty=format: | sort | uniq -c

# 3. 找到高频修改的文件（Bug高发区）
git log --format=format: --name-only | sort | uniq -c | sort -r | head -20
```

## 延伸思考

1. 是否可能让AI自动完成"漏斗筛选"？
2. 上下文筛选策略在不同编程范式（OOP vs FP）下有何不同？

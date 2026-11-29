# 参考资料 5：Skeleton Code（骨架代码）压缩方法

## 关键概念速查

### Skeleton Code
将完整的函数实现压缩为只保留结构信息的"骨架"，包括：
- 函数签名（保留）
- 核心逻辑的注释描述（保留）
- 外部依赖调用（保留）
- 具体实现细节（省略）

### 压缩效果
```
100行原始代码 → 35行骨架代码 → 节省~82% Token
同时保留所有关键的语义和结构信息
```

## 推荐阅读

- **John Ousterhout** — "A Philosophy of Software Design" (2018)
  - Stanford教授关于"深模块"vs"浅模块"的讨论，与Skeleton Code中"保留什么接口"相关

- **Kent Beck** — "Implementation Patterns" (2007)
  - 代码结构的模式分类，帮助识别Skeleton中应保留的结构

## Skeleton Code压缩规则

| 保留 | 省略 | 原因 |
|------|------|------|
| 函数签名 | 函数体实现 | 签名定义了"契约" |
| 注释描述 | 具体的if/for/while | 注释传递了意图 |
| 外部API调用 | 本地变量赋值 | API调用表示依赖 |
| 异常类型 | 异常的具体消息 | 异常类型是接口的一部分 |
| return类型 | 中间计算过程 | 返回类型是契约的一部分 |

## 延伸思考

1. 是否可能让AI自动生成"Skeleton Code"——AI压缩自己的输出？
2. Skeleton Code过度压缩是否会丢失重要的实现细节？

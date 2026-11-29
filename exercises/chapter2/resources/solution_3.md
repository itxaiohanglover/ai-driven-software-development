# 参考资料 3：非确定性编程及其对软件工程的破坏

## 关键概念速查

### 非确定性编程（Non-Deterministic Programming）
相同的输入（Prompt + 上下文）多次运行，可能产生不同的输出（代码实现）。

### 非确定性的来源
```
1. 模型层面：
   - Temperature 参数（> 0 时引入随机性）
   - Top-p / Top-k 采样策略
   - 模型权重的浮点精度差异

2. 上下文层面：
   - 对话历史的微小变化
   - 上下文中文件顺序的变化
   - 上下文截断导致的信息变化

3. 模型更新：
   - 模型版本升级改变输出行为
   - 同一模型在不同部署环境中的微小差异
```

## 推荐阅读

- **Martin Fowler** — "Deterministic and Non-Deterministic Systems"
  - 软件系统中确定性的重要性和非确定性的挑战

- **Google SRE** — "Building Secure and Reliable Systems" (Chapter: Design for Understandability)
  - 可理解性和可复现性在可靠系统设计中的角色

- **OpenAI** — "Deterministic Outputs with GPT" (Seed parameter)
  - 了解如何使用 seed 参数提高输出的确定性

## 降低非确定性的工程实践

| 方法 | 效果 | 代价 |
|------|------|------|
| Temperature = 0 | 大幅降低随机性 | 输出可能单一、创意性降低 |
| 固定Seed | 锁定随机种子 | API不一定支持 |
| SDD（规格驱动） | 约束输出空间 | 需要写规格的成本 |
| 版本锁定 | 固定模型版本 | 无法享受模型升级 |
| 代码Git管理 | 事后追溯 | 不解决生成时的不确定性 |

## 延伸思考

1. 非确定性在什么情况下反而是优势（如创意编码、探索性编程）？
2. 有没有可能设计一种"确定性AI编程接口"？

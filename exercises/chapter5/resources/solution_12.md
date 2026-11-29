# 参考资料 12：通过上下文工程减少AI幻觉

## 关键概念速查

### AI幻觉（Hallucination）
模型生成的内容看起来合理但与事实不符。

### 代码场景的典型幻觉
- 调用不存在的函数/API
- 引用不存在的库/包
- 使用不存在的文件路径
- 编造配置参数

## 推荐阅读

- **Ji et al.** — "Survey of Hallucination in Natural Language Generation" (2023)
  - AI幻觉的全面综述

- **Anthropic** — "Reducing Hallucinations in Claude"
  - Anthropic关于减少幻觉的技术和方法

- **OpenAI** — "Citing Sources in GPT"
  - GPT的引用来源功能及其对减少幻觉的意义

## 三个防幻觉角度速查

```
结构（Structure）：
  ✓ 分层清晰的信息组织
  ✓ 显式标记信息边界
  ✓ 约束先行的布局

内容（Content）：
  ✓ 提供"地面真相"（Ground Truth）
  ✓ 包含反事实信息
  ✓ 精确的类型和接口定义

机制（Mechanism）：
  ✓ 强制引用验证
  ✓ 分步推理（Chain-of-Thought）
  ✓ 低温度 + 高约束
  ✓ 检查-修复循环
```

## 延伸思考

1. 幻觉是LLM的根本性缺陷还是可工程化解决的问题？
2. 减少幻觉和保持创造性之间是否存在矛盾？

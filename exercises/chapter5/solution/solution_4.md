# 解答 4：设计符合"三明治布局法"的Prompt

## 场景设定

**任务**：修复一个支付模块的Bug——当用户使用优惠券后，退款金额计算错误。

**给定上下文**：
1. 项目规则：TypeScript + Express + Prisma，错误处理规范
2. API文档：退款API的接口定义
3. 报错信息：具体的错误日志

## 三明治布局法Prompt设计

````markdown
## 【顶层：规则与约束 - 高注意力区】

### 项目规范（不可违反）
- 语言：TypeScript strict mode
- 框架：Express.js 4.x + Prisma ORM
- 错误处理：所有异步操作必须用 try-catch，使用 AppError 类
- 金额计算：必须使用 Decimal 类型，禁止使用浮点数进行金额运算
- 日志：使用 logger.error() 记录所有异常，包含 traceId

### 当前任务约束
- 只修改 `src/services/refundService.ts`
- 不要修改数据库 Schema
- 保持现有的函数签名不变

---

## 【中层：参考文档与API定义 - 低注意力区】

### 退款API接口定义
```typescript
// POST /api/refund
interface RefundRequest {
  orderId: string;
  couponCode?: string;
  refundReason: string;
}

interface RefundResponse {
  refundId: string;
  originalAmount: Decimal;
  couponDiscount: Decimal;
  refundAmount: Decimal;
  status: 'pending' | 'completed' | 'failed';
}
```

### 优惠券服务摘要
`CouponService.calculateDiscount(orderAmount, couponCode)` 
→ 返回折扣金额（Decimal类型），如果优惠券无效返回 0

### 订单服务摘要
`OrderService.getOrder(orderId)` 
→ 返回订单详情，包含 `paidAmount: Decimal`、`couponCode?: string`

---

## 【底层：报错信息与具体代码 - 高注意力区】

### 报错信息
```
Error: Refund amount exceeds paid amount
  at RefundService.calculateRefundAmount (src/services/refundService.ts:47)
  at RefundController.createRefund (src/controllers/refundController.ts:23)

Details:
  Paid amount: 80.00
  Refund calculated: 100.00
  Coupon used: NEWUSER20 (20元折扣)
```

### 当前有问题的代码
```typescript
// src/services/refundService.ts (第35-55行)
async calculateRefundAmount(orderId: string, couponCode?: string): Promise<Decimal> {
  const order = await OrderService.getOrder(orderId);
  const paidAmount = order.paidAmount;  // 用户实际支付金额

  // BUG: 这里应该退还用户实际支付金额，
  // 但错误地返回了订单原始金额（未扣除优惠券）
  return order.originalAmount;  // ← 这里应该是 paidAmount
}
```

### 期望行为
- 退款金额 = 用户实际支付金额（已扣除优惠券）
- 如果使用了优惠券，退款时也应考虑优惠券的条款
- 部分退款时，优惠券折扣按比例计算

### 请修复以上Bug，要求：
1. 只修改 `calculateRefundAmount` 函数
2. 保持 Decimal 类型进行所有计算
3. 添加适当的错误处理
4. 添加日志记录
````

## 三明治布局法的关键设计原则

### 1. 顶层（开头）- 规则与约束
**为什么放这里**：利用"首因效应"，确保AI首先读取并记住这些约束。
**包含内容**：
- 项目规范（TypeScript、框架、命名约定）
- 硬约束（不修改哪些文件、保持什么签名）
- 安全策略

### 2. 中层（中间）- 参考信息
**为什么放这里**：参考信息需要时查阅，不需要强记。
**包含内容**：
- API文档摘要（不需要完整文档）
- 依赖函数的签名和功能摘要
- 类型定义（只包含相关的）

### 3. 底层（结尾）- 具体任务
**为什么放这里**：利用"近因效应"，确保AI在生成时最关注当前任务。
**包含内容**：
- 报错信息（精确）
- 需要修改的具体代码
- 期望的输出和行为
- 明确的指令

## 为什么这个Prompt有效

| 设计要素 | 如何避免Lost in the Middle |
|---------|---------------------------|
| 约束在开头 | 首因效应，AI首先看到并记住 |
| 指令在结尾 | 近因效应，AI生成时最关注 |
| 参考信息在中间 | 即使被部分遗忘，也不影响核心任务 |
| 上下文精简 | 每个部分都经过压缩，总Token可控 |
| 约束重复 | 关键约束（Decimal类型）在开头和结尾都提及 |

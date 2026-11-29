# 解答 8：抽象分支与绞杀者模式

## 两种重构模式的定义

| 模式 | 一句话定义 | 适用场景 |
|------|----------|---------|
| **抽象分支** | 通过引入抽象层来替换实现 | 替换同一功能的不同实现 |
| **绞杀者模式** | 通过逐步"绞杀"旧系统来替换整个服务/模块 | 替换整个遗留系统或大模块 |

---

## 抽象分支（Branch by Abstraction）

### 核心思想
在替换发生之前，先引入一个**抽象层**。新旧实现在抽象层之下并存，直到所有调用方迁移到新实现。

### 步骤
```
Step 1: 识别需要替换的代码
  OldPaymentGateway（直接依赖）

Step 2: 创建抽象层
  interface IPaymentGateway { ... }

Step 3: 让旧实现遵循抽象
  class OldPaymentGateway implements IPaymentGateway

Step 4: 创建新实现
  class NewPaymentGateway implements IPaymentGateway

Step 5: 通过配置/开关切换到新实现
  config.paymentGateway = 'new'

Step 6: 验证后删除旧实现
  删除 OldPaymentGateway
```

### 代码示例
```typescript
// Step 1: 引入抽象
interface IPaymentGateway {
  charge(amount: Decimal): Promise<ChargeResult>;
}

// Step 2: 旧实现遵循抽象
class StripePaymentGateway implements IPaymentGateway {
  charge(amount: Decimal): Promise<ChargeResult> {
    // 现有的 Stripe 逻辑
  }
}

// Step 3: 新实现
class AdyenPaymentGateway implements IPaymentGateway {
  charge(amount: Decimal): Promise<ChargeResult> {
    // 新的 Adyen 逻辑
  }
}

// Step 4: 工厂/配置切换
const gateway = config.useNewPayment 
  ? new AdyenPaymentGateway()
  : new StripePaymentGateway();
```

### 优点
- 风险低（可随时回滚到旧实现）
- 可逐步迁移（不是一次性切换）
- 新旧可以并行对比验证

### 缺点
- 需要额外设计抽象层
- 如果新旧实现差异大，抽象层设计困难

---

## 绞杀者模式（Strangler Fig Pattern）

### 核心思想
名字来源于绞杀榕（一种植物，缠绕在大树上逐渐取代大树）。在软件中：**新系统从边缘开始逐步替代旧系统的功能，直到旧系统完全被"绞杀"。**

### 步骤
```
Step 1: 识别旧系统的功能边界
  旧订单系统：下单、支付、退款、查询、报表

Step 2: 在旧系统外围建立路由/代理
  Nginx/API Gateway 路由层

Step 3: 逐个迁移功能到新系统
  第1个月：新系统处理"下单"（新创建的逻辑）
  第2个月：新系统处理"支付"
  第3个月：新系统处理"退款"
  ...

Step 4: 旧系统只处理剩余功能
  旧系统：只剩"查询"和"报表"

Step 5: 全部迁移完毕，删除旧系统
```

### 架构示意
```
         ┌──────────┐
         │  Router  │
         └────┬─────┘
              │
    ┌─────────┼─────────┐
    ▼         ▼         ▼
┌────────┐ ┌────────┐ ┌────────┐
│ /order │ │ /refund│ │ /report│
│   →新  │ │   →旧  │ │   →旧  │
└────────┘ └────────┘ └────────┘

随迁移进度：
  逐步将路由从"→旧"改为"→新"
```

### 优点
- 旧系统始终保持可用（业务不中断）
- 按功能逐个迁移，每步都可验证
- 适合大型遗留系统

### 缺点
- 需要维护新旧两套系统一段时间
- 数据同步可能成为挑战

---

## 对比总结

| 维度 | 抽象分支 | 绞杀者模式 |
|------|---------|-----------|
| **替换粒度** | 模块/组件级 | 系统/服务级 |
| **替换方式** | 通过抽象层切换实现 | 通过路由层逐步迁移 |
| **并行运行** | 新旧代码在同一进程 | 新旧系统独立运行 |
| **复杂度** | 中 | 高 |
| **适用** | 同一功能的不同实现 | 整个遗留系统替换 |
| **数据迁移** | 通常不需要 | 通常需要 |

## 何时使用哪种

```
需要替换：
  ├── 一个数据库驱动？ → 抽象分支
  ├── 一个支付网关？ → 抽象分支
  ├── 一个第三方SDK版本？ → 抽象分支
  ├── 整个后端服务？ → 绞杀者模式
  ├── 一个单体拆分为微服务？ → 绞杀者模式
  └── 一个遗留CMS？ → 绞杀者模式
```

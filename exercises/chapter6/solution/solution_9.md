# 解答 9：设计一个多智能体协作流程用于Web项目开发

## 项目场景

开发一个**在线书店**Web应用，包含：
- 用户浏览和搜索图书
- 购物车和下单
- 用户认证和个人中心
- 管理员后台（图书管理、订单管理）

## 多智能体架构设计

### Agent角色分配

```
┌─────────────────────────────────────────────┐
│         Orchestrator Agent (编排者)          │
│    任务分配、接口对齐、进度追踪、质量把关      │
└──┬──────────┬──────────┬──────────┬─────────┘
   │          │          │          │
   ▼          ▼          ▼          ▼
┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐
│Front │ │Back  │ │DB    │ │Test  │
│end   │ │end   │ │Agent │ │Agent │
│Agent │ │Agent │ │      │ │      │
└──────┘ └──────┘ └──────┘ └──────┘
```

### 各Agent的职责和规格

#### Orchestrator Agent（编排者）
- **职责**：全局协调和决策
- **输入**：项目需求文档
- **输出**：任务分配计划、接口契约、进度报告
- **不负责**：具体的代码编写

#### Frontend Agent（前端）
- **职责**：React组件、页面路由、状态管理、UI交互
- **技术栈**：React + TypeScript + Tailwind CSS + React Router
- **输出产物**：组件代码、页面代码、前端类型定义

#### Backend Agent（后端）
- **职责**：API设计、业务逻辑、数据验证、认证
- **技术栈**：Node.js + Express + TypeScript + JWT
- **输出产物**：API路由、Service层、中间件、后端类型定义

#### Database Agent（数据库）
- **职责**：数据模型设计、Schema定义、迁移脚本
- **技术栈**：PostgreSQL + Prisma ORM
- **输出产物**：Prisma Schema、迁移脚本、种子数据

#### Test Agent（测试）
- **职责**：测试策略、测试用例编写、测试执行
- **技术栈**：Vitest + React Testing Library + Supertest
- **输出产物**：单元测试、集成测试、E2E测试

---

## 协作流程

### 阶段一：需求分析与接口对齐

```
Orchestrator Agent 输入：完整的需求文档

Step 1: Orchestrator 分析需求，输出架构方案
  ↓ (分发给各Agent审核)
  
Step 2: 各Agent从各自角度审核
  Frontend Agent: "建议将图书列表和搜索合并为一个页面"
  Backend Agent: "购物车需要与订单共享价格计算逻辑"
  Database Agent: "建议Book和Order使用不同的Schema"
  
Step 3: Orchestrator 整合反馈，输出最终方案 + 接口契约
```

**接口契约示例**（关键！）：
```typescript
// 由Orchestrator定义，各Agent必须遵守

// 图书API契约
GET /api/books?page=1&limit=20&search=keyword → {
  data: Book[],
  total: number,
  page: number
}

// Book类型契约（Frontend和Backend必须一致）
interface Book {
  id: string;
  title: string;
  author: string;
  price: Decimal;
  cover: string;
  stock: number;
}
```

### 阶段二：并行开发

```
                    ┌─────────────┐
                    │Orchestrator │
                    └──────┬──────┘
                           │ 分配任务+契约
           ┌───────────────┼───────────────┐
           │               │               │
           ▼               ▼               ▼
     ┌──────────┐   ┌──────────┐   ┌──────────┐
     │DB Agent  │   │Back Agent│   │Front Agent│
     │(先开始)   │   │(依赖DB)  │   │(依赖Back) │
     └────┬─────┘   └────┬─────┘   └────┬─────┘
          │              │              │
          ▼              ▼              ▼
     Schema定义    API实现(依赖    UI实现(依赖
     迁移脚本      Schema契约)    API契约)
          │              │              │
          └──────────────┴──────────────┘
                         │
                         ▼
                  ┌──────────┐
                  │Test Agent│
                  │(在所有输出后)│
                  └──────────┘
```

**并行执行的具体任务**：

```
Database Agent（第1步）:
  Task 1: 设计 prisma.schema（User, Book, Order, OrderItem, Cart）
  Task 2: 编写迁移脚本
  Task 3: 编写种子数据（10本示例图书）

Backend Agent（第2步，数据库Schema确定后开始）:
  Task 4: 实现图书API（/api/books）
  Task 5: 实现用户认证（/api/auth）
  Task 6: 实现购物车API（/api/cart）
  Task 7: 实现订单API（/api/orders）

Frontend Agent（第3步，API契约确定后可与Backend并行）:
  Task 8: 创建页面路由和布局
  Task 9: 实现图书列表/搜索页（Mock API数据先开发）
  Task 10: 实现购物车页面
  Task 11: 实现用户登录/注册页面
  Task 12: 替换Mock API为真实API

Test Agent（第4步，各模块完成后）:
  Task 13: 数据库测试（Schema正确性）
  Task 14: API集成测试
  Task 15: 前端组件测试
  Task 16: E2E测试（核心流程）
```

### 阶段三：集成与验证

```
Step 1: Orchestrator 检查各Agent输出是否符合契约
  "Frontend 的 Book 类型是否与 Backend API 一致？"
  "Backend 的接口是否返回了 Frontend 需要的所有字段？"
  
Step 2: Test Agent 运行完整测试套件
  如果失败 → 问题分配给对应Agent修复
  
Step 3: Orchestrator 进行最终验收
  - 所有API端点可正常调用
  - 核心用户流程可走通（浏览→加入购物车→下单）
  - 错误处理完善
  - 代码风格一致
```

### 阶段四：冲突解决与协调

当不同Agent的输出出现冲突时：

```
冲突检测：Orchestrator定期执行"契约检查"

示例冲突：
  Frontend期望: GET /api/books 返回 { books: Book[], count: number }
  Backend实现: GET /api/books 返回 { data: Book[], total: number }

冲突解决流程：
  1. Orchestrator检测到字段名不一致
  2. 分析影响范围（Frontend需要改3个文件，Backend需要改1个文件）
  3. 决策：Backend修改为 { books, count }（影响更小）
  4. Backend Agent重新生成修正后的代码
  5. Frontend Agent验证新接口符合需求
```

---

## 协作流程的关键设计原则

| 原则 | 说明 |
|------|------|
| **契约优先** | 各Agent在接口契约上达成一致后才开始编码 |
| **异步并行** | 各Agent在契约框架内独立并行工作 |
| **定期同步** | Orchestrator定期检查各Agent进度和一致性 |
| **冲突前置** | 接口不一致在集成阶段之前就被发现和解决 |
| **关注点分离** | 每个Agent只关注自己的领域，减少上下文负担 |
| **渐进交付** | DB → Backend → Frontend → Test，逐步验证 |

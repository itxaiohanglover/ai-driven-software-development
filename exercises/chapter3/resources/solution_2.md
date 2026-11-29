# 参考资料 2：Intent意图工程与需求可验证性

## 关键概念速查

### Intent Engineering（意图工程）
将人类的模糊需求系统性地转化为AI可以准确理解和执行的结构化意图描述的工程实践。

### 意图精炼的过程
```
模糊意图："我想要一个用户管理功能"
    ↓ 第1轮精炼
"用户注册、登录、个人信息编辑"
    ↓ 第2轮精炼
"用户注册：邮箱+密码 → 邮箱验证 → 激活账号"
"用户登录：邮箱+密码 → JWT Token → 24h有效期"
"个人信息：可编辑昵称、头像、个人简介"
    ↓ 第3轮精炼（可验证）
"POST /register body:{email,password} → 发送验证邮件 → 返回200"
"POST /login body:{email,password} → 验证 → 返回{token,user}"
"PUT /profile body:{nickname?,avatar?,bio?} → 验证 → 返回{user}"
```

## 推荐阅读

- **Tom DeMarco** — "Structured Analysis and System Specification" (1979)
  - 结构化需求分析的经典著作

- **Gojko Adzic** — "Specification by Example" (2011)
  - "实例化需求"方法——用具体例子驱动开发，是AI时代可验证需求的先驱

- **Alistair Cockburn** — "Writing Effective Use Cases" (2000)
  - 用例编写方法论，其中"可验证的验收条件"是核心概念

## 可验证需求模板

```markdown
## 功能：用户登录

### 正常场景
- GIVEN 用户已注册且未登录
- WHEN 用户提交 {email:"test@example.com", password:"Correct123"}
- THEN 返回 200 + {token: "<JWT>", user: {id, email, name}}
- AND token有效期24小时

### 异常场景
- GIVEN 密码错误
- WHEN 登录请求
- THEN 返回 401 + {error: "INVALID_CREDENTIALS"}

### 边界场景
- GIVEN 连续5次密码错误
- WHEN 第6次尝试
- THEN 返回 429 + {error: "ACCOUNT_LOCKED", retryAfter: 900}
```

## 延伸思考

1. 意图工程是否会催生一个新的职业角色——"意图工程师"？
2. 如何避免"过度规范化"——为了可验证而让需求变得过于复杂？

# 解答 2：代码评审中AI主要关注的五个质量维度

## 五大质量维度

```
代码评审的AI五大维度：

1. 正确性（Correctness）     → 代码逻辑对不对
2. 安全性（Security）        → 代码有没有漏洞
3. 可维护性（Maintainability）→ 代码好不好改
4. 性能（Performance）       → 代码快不快
5. 一致性（Consistency）     → 代码风格统一不统一
```

---

## 1. 正确性（Correctness）

### 解决什么问题
代码的行为是否符合预期？逻辑是否正确处理了所有情况？

### AI检查要点
- **边界条件处理**：空数组、null/undefined、0值、负数等是否处理
- **错误处理**：异常路径是否有适当的try-catch或error propagation
- **类型安全**：是否有类型不匹配、强制类型转换的风险
- **逻辑完整性**：条件分支是否覆盖了所有情况（是否有遗漏的else/default）
- **副作用**：函数是否有未预期的副作用

### 示例
```typescript
// ❌ AI标记的问题
function getFirstItem(arr: Item[]): Item {
  return arr[0];  // 如果 arr 是空数组，返回 undefined 而非 Item
}

// ✅ 修复后
function getFirstItem(arr: Item[]): Item | undefined {
  return arr[0];
}
```

---

## 2. 安全性（Security）

### 解决什么问题
代码是否引入了安全漏洞？是否可能被恶意利用？

### AI检查要点
- **注入攻击**：是否存在SQL注入、命令注入、XSS的风险
- **认证和授权**：是否有权限检查遗漏、Token泄露
- **敏感数据**：是否在日志/错误消息中泄露了密码、密钥、用户数据
- **依赖安全**：引入的第三方包是否有已知漏洞
- **加密使用**：加密算法是否过时（如MD5）、密钥是否硬编码

### 示例
```python
# ❌ AI标记的问题
query = f"SELECT * FROM users WHERE name = '{user_input}'"  # SQL注入

# ✅ 修复后
query = "SELECT * FROM users WHERE name = ?"
cursor.execute(query, (user_input,))  # 参数化查询
```

---

## 3. 可维护性（Maintainability）

### 解决什么问题
代码是否易于理解、修改和扩展？

### AI检查要点
- **命名质量**：变量、函数、类名是否清晰表达意图
- **函数复杂度**：是否存在过长的函数、过深的嵌套、过多的参数
- **代码重复**：是否有可提取的重复逻辑
- **模块职责**：模块/类是否有清晰的单一职责
- **魔法数字**：是否有未解释的硬编码数值
- **注释质量**：注释是否解释了Why而非What

### 示例
```javascript
// ❌ AI标记的问题
function p(d, r) {          // 命名不清
  if (d.t === 'premium') {  // 魔法字符串
    return d.a * 0.1 * r;   // 魔法数字
  }
}

// ✅ 修复后
function calculateDiscountPrice(order: Order, discountRate: number): number {
  const PREMIUM_DISCOUNT_MULTIPLIER = 0.1;
  if (order.type === OrderType.PREMIUM) {
    return order.amount * PREMIUM_DISCOUNT_MULTIPLIER * discountRate;
  }
}
```

---

## 4. 性能（Performance）

### 解决什么问题
代码是否存在不必要的性能问题？

### AI检查要点
- **N+1查询**：是否在循环中执行数据库查询
- **不必要的计算**：是否有在循环中重复计算不变值
- **内存泄漏**：是否有未清理的监听器、定时器、闭包引用
- **大O复杂度**：算法的时间复杂度是否合理
- **缺少缓存**：是否有频繁计算的昂贵结果可以缓存
- **不恰当的UI重渲染**：React/Vue中是否有不必要的组件重渲染

### 示例
```typescript
// ❌ AI标记的问题（N+1查询）
for (const userId of userIds) {
  const user = await db.user.findUnique({ where: { id: userId } });  // N次查询
}

// ✅ 修复后
const users = await db.user.findMany({ where: { id: { in: userIds } } });  // 1次查询
```

---

## 5. 一致性（Consistency）

### 解决什么问题
代码风格和模式是否与项目整体保持一致？

### AI检查要点
- **命名规范**：是否与项目命名约定一致（camelCase、PascalCase等）
- **文件组织**：新文件是否放在正确的目录
- **导入顺序**：import的组织方式是否与项目一致
- **错误处理模式**：是否使用了项目统一的错误处理方式
- **设计模式**：是否使用了与项目一致的模式（如都用class组件或都用function组件）
- **API风格**：REST API的URL命名、响应格式是否一致

### 示例
```typescript
// 项目约定：所有API响应格式 { data, message }
// ❌ AI标记的问题
app.get('/users', (req, res) => {
  res.json({ users: userList });  // 不一致的响应格式
});

// ✅ 修复后
app.get('/users', (req, res) => {
  res.json({ data: userList, message: 'success' });
});
```

---

## 五维度的优先级

```
P0（阻断）：安全性 → 有安全漏洞必须修复才能合并
P1（重要）：正确性 → 逻辑错误必须修复
P2（应该）：可维护性 → 严重问题需要修复
P3（建议）：性能 → 非关键路径可以标记TODO
P4（提示）：一致性 → 自动化工具可以修复的放这一层
```

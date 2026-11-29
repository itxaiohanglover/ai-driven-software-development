# 解答 6：AI代码安全防护的"三层体系结构"

## 三层体系结构总览

```
┌─────────────────────────────────────────────────┐
│              第一层：预防层 (Prevention)           │
│        在AI生成代码之前阻止安全问题产生             │
│  · Prompt中的安全约束                             │
│  · 项目安全规范(.cursor/rules)                    │
│  · 安全代码模板                                   │
└────────────────────────┬────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────┐
│             第二层：检测层 (Detection)             │
│        AI生成代码后自动发现安全问题                 │
│  · 静态分析(SAST)                                 │
│  · 依赖安全扫描                                   │
│  · AI代码安全审查                                 │
└────────────────────────┬────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────┐
│             第三层：响应层 (Response)              │
│         发现安全问题后的处理流程                    │
│  · 自动修复（AI驱动的修复）                        │
│  · 人工安全审查升级                               │
│  · 安全知识反馈到预防层                           │
└─────────────────────────────────────────────────┘
```

---

## 第一层：预防层（Prevention）

### 目标
在AI生成代码之前，就建立安全护栏，减少生成不安全代码的概率。

### 机制

**1. Prompt中的安全约束**
```markdown
# 每个AI代码生成任务的Prompt都应包含：

## 安全约束（不可违反）
1. 所有数据库查询必须使用参数化查询（禁止字符串拼接SQL）
2. 所有用户输入必须验证和消毒（使用 Zod/Yup 等验证库）
3. 密码必须使用 bcrypt/argon2 哈希（禁止明文存储）
4. API路由必须验证用户认证（除非明确标记为公开）
5. 禁止在前端代码中嵌入密钥/Token/密码
6. 使用安全的HTTP头（Helmet等）
7. 文件上传必须限制类型和大小
```

**2. 项目级安全规范文件**
```yaml
# .cursor/rules 中的安全部分
security:
  sql: "Always use parameterized queries via Prisma ORM"
  xss: "Never use dangerouslySetInnerHTML without sanitization"
  auth: "All API routes must use authMiddleware except /api/auth/*"
  secrets: "All secrets in environment variables, never in code"
  encryption: "Use AES-256-GCM for sensitive data encryption"
  rate_limit: "All public APIs must have rate limiting"
```

**3. 安全代码模板**
为常见安全敏感操作提供经过审查的代码模板：
```typescript
// 认证中间件模板（AI基于此生成，而非从零编写）
import { Request, Response, NextFunction } from 'express';
import jwt from 'jsonwebtoken';

export async function authMiddleware(
  req: Request, 
  res: Response, 
  next: NextFunction
) {
  // [AI: 在此添加认证逻辑，遵循以下规则：
  //  1. 从 Authorization header 提取 Bearer token
  //  2. 使用 process.env.JWT_SECRET 验证
  //  3. 验证失败返回 401
  //  4. 将 decoded user 挂载到 req.user]
}
```

---

## 第二层：检测层（Detection）

### 目标
AI生成代码后，通过自动化工具检测安全问题。

### 机制

**1. 静态应用安全测试（SAST）**

| 工具 | 用途 | 集成方式 |
|------|------|---------|
| **Semgrep** | 多语言安全规则检查 | pre-commit hook / CI |
| **SonarQube** | 代码质量+安全 | CI pipeline |
| **ESLint security plugins** | JavaScript/TS安全规则 | 编辑器实时 + pre-commit |
| **Bandit** | Python安全扫描 | CI pipeline |
| **Bearer** | 数据泄露检测 | CI pipeline |

**配置示例**：
```yaml
# .github/workflows/security-scan.yml
steps:
  - name: Run Semgrep
    run: semgrep --config=auto --error
    
  - name: Run npm audit
    run: npm audit --audit-level=high
```

**2. 依赖安全扫描**
```bash
# 检查依赖中是否有已知漏洞
npm audit
pip-audit
bundle-audit
# → 在CI中配置，任何high/critical漏洞阻断合并
```

**3. AI辅助安全审查**
```
让另一个AI（或同一AI但切换审查角色）审查生成的代码：

Prompt:
"请从安全角度审查以下AI生成的代码，检查：
1. SQL注入风险
2. XSS风险
3. 认证/授权遗漏
4. 敏感数据泄露
5. 不安全的加密使用
6. 依赖注入风险"
```

---

## 第三层：响应层（Response）

### 目标
发现安全问题后，高效地修复和防止同类问题再次出现。

### 机制

**1. 自动修复（AI驱动的安全修复）**
```
发现问题 → 自动描述给AI → AI生成修复 → 验证修复 → 合并

示例：
SAST发现：第45行存在SQL注入
  → 自动将问题发送给AI
  → AI Prompt："第45行存在SQL注入，请使用参数化查询修复"
  → AI生成修复代码
  → 运行SAST确认修复
  → 提交
```

**2. 手动升级处理**
```
安全问题分级：low / medium / high / critical

low → 自动修复
medium → 自动修复 + 人工确认
high → 人工安全审查 + 修复
critical → 阻断所有合并 + 安全团队介入
```

**3. 安全知识反馈循环**
```
响应层发现的问题 → 分析根因 → 反馈到预防层

示例：
检测层多次发现XSS漏洞 → 
  → 分析：AI在生成表单组件时缺少输入消毒
  → 反馈到预防层：
    1. 在Prompt模板中强化XSS约束
    2. 创建安全的表单组件模板
    3. 在ESLint规则中添加更严格的XSS检查
```

---

## 三层协同的工作流程

```
开发者提出需求
    ↓
【预防层】Prompt注入安全约束 + 使用安全模板
    ↓
AI生成代码
    ↓
【检测层】
  ├── 第1关：编辑器实时Lint → 实时发现问题
  │   （问题在此阶段修复成本最低）
  ├── 第2关：pre-commit SAST扫描 → 提交前发现问题
  │   （阻止不安全代码进入仓库）
  └── 第3关：CI pipeline全面扫描 → 合并前发现问题
      （最后防线）
    ↓
【响应层】
  ├── 自动修复（AI修正 + 自动验证）
  ├── 人工审查（高风险问题）
  └── 反馈到预防层（防止同类问题）
    ↓
安全代码合并
```

## 各层的核心指标

| 层 | 核心指标 | 目标 |
|-----|---------|------|
| 预防层 | 安全规则覆盖率 | >95%的已知风险类型有对应的预防规则 |
| 检测层 | 检出率（Recall） | >90%的安全漏洞被检测到 |
| 响应层 | 修复时间（MTTR） | High+漏洞 < 24小时修复 |
| 整体 | 安全逃逸率 | <1%的安全漏洞进入生产环境 |

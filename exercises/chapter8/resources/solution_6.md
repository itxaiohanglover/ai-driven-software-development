# 参考资料 6：AI代码安全防护的"三层体系结构"

## 关键概念速查

### 三层体系
```
第一层 — 预防层（Prevention）
  目标：在生成前阻止安全问题产生
  手段：Prompt安全约束 + 项目规范 + 代码模板

第二层 — 检测层（Detection）
  目标：生成后自动发现安全问题
  手段：SAST + 依赖扫描 + AI安全审查

第三层 — 响应层（Response）
  目标：发现问题后高效修复和预防
  手段：自动修复 + 人工审查 + 反馈循环
```

## 推荐阅读

- **OWASP** — "OWASP Top 10" (Web Application)
  - Web应用安全风险的权威分类

- **OWASP** — "OWASP Top 10 for LLM Applications" (2024)
  - LLM应用特有的安全风险

- **NIST** — "Secure Software Development Framework (SSDF)"
  - 安全软件开发的框架和标准

## 安全工具栈

| 工具 | 用途 | 层 |
|------|------|-----|
| Semgrep | 多语言SAST | 检测层 |
| npm audit | 依赖漏洞扫描 | 检测层 |
| ESLint security | JS/TS安全规则 | 检测层 |
| SonarQube | 代码质量+安全 | 检测层 |
| Project rules | 安全约束 | 预防层 |

## 延伸思考

1. 三层体系中，哪一层在AI场景下最难自动化？
2. AI能生成安全代码，也能被用来生成攻击代码——如何平衡这种双重性？

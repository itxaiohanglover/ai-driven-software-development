# 第八章质量保障练习

这是内存会话状态的教学替身，不提供用户认证、过期、撤销、多用户隔离或生产级凭据保护。最终实现接受原有调用方式，但不使用用户名和口令；不要接入真实登录服务。

## 来源与文件

1. 基础项目为 Kanttha/cicdtest，核读提交 f6b6198675f25393c8a33d75dd211211e38a765c。本目录改为只读 lint，补入锁定文件、回归测试、随机标识实现与最小 GitHub 工作流。示例的教学改动与上游原始版本应分别核对。
2. stages 保存初始实现、初始测试、五项回归测试与修复实现。src/tests 默认是修复后状态；Jest 仅收集 tests 目录，stages 中的文件需复制后使用。
3. 开发工具沿用上游 ESLint 8、Jest 29 等版本并以锁定文件固定，不代表当前推荐版本。npm 安装可能提示已停止维护的软件包；本练习不将安装成功当成依赖安全审查通过。产品项目应单独评估和升级工具链。

## 本地复现

将本目录完整复制到书稿仓库以外的独立目录，包含隐藏的 .github、.gitignore、.eslintrc.js 和 .prettierrc。不要在书稿内部初始化练习仓库。

```sh
npm ci
cp stages/session.before.js src/auth/session.js
cp stages/session.baseline.test.js tests/auth/session.test.js
npm run lint
npm test -- --runInBand
cp stages/session.regression.test.js tests/auth/session.test.js
npm test -- --runInBand
# 此时应有两个失败用例，之后才应用修复
cp stages/session.after.js src/auth/session.js
npm run lint
npm test -- --runInBand
```

ESLint 若报告多余的回车字符，在安装依赖后、第一次复制文件前运行 `npm exec -- prettier --write --end-of-line lf "stages/*.js"`，然后继续流程。

初始两个测试通过，新增回归在旧实现上三项通过、两项失败。修复后五项通过。测试固定时钟以复现重复令牌，修复后的随机标识独立于时钟。

## GitHub 操作

1. 在自己的独立练习仓库提交基线，推送 main，确认 Quality 工作流运行；代码文件本身不能配置远程分支保护。
2. 在仓库设置中启用 PR 和必需的 quality 检查。审批、绕过身份及功能可用性以当前账号方案为准。
3. 新建修复分支，提交回归测试并发起待评审的 PR。用无绕过权限的身份确认失败的必需检查阻止合并，并保存日志与提交标识。
4. 应用修复后推送同一分支，核对当前提交的结果与评审，按权限合并并检查主干。本目录没有运行服务与部署目标，不包含部署成功的证据。

本轮本地实测日志在 references/ch08/03-GitHub质量练习，远程分支保护、PR 合并和部署仍需读者在自己的仓库操作。

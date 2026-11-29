# 第九章关键模块练习

本目录验证配置、结果契约、模拟模型调用与事件入口，是完整代码审查系统的关键模块练习。没有前端、数据库、持久队列、GitHub 读取或回写实现，也不包含生产部署入口。

## 运行

从书籍仓库根目录进入本目录后运行：

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ruff check .
python -m pytest -q
```

上面是 macOS 与 Linux 的写法。Windows PowerShell 用 `py -3.12 -m venv .venv` 创建环境，用 `.\.venv\Scripts\Activate.ps1` 激活。也可以跳过激活，在后续三条命令里用 `.\.venv\Scripts\python.exe` 替换 `python`。

测试清理对应环境变量并禁用 `.env`，所有模型 HTTP 请求使用 MockTransport，不需要任何真实密钥。依赖按2026-11-28实际验证环境锁定，代表本次验证所用平台，不代表所有平台均已验证；当前 FastAPI 测试客户端提示迁移至 httpx2 的弃用警告；本练习保留已验证的 httpx 适配，不将此警告隐去。

没有公网地址时，用 `local_demo.py` 在回环地址走一遍事件入口。它用固定的练习密钥 `exercise-only` 签名，把回调换成打印语句，不读取 `.env`，也不访问 GitHub：

```sh
python local_demo.py serve   # 终端一：127.0.0.1:8000 起服务
python local_demo.py pr      # 终端二：投递 pull_request 事件；ping 只测通路
```

`pr` 期望拿到 `HTTP 202` 与投递编号 `demo-pr-01`，服务端随后打印 `Mock reviewer: demo/reviewer PR #42`。重复执行同一个动作会命中同一投递编号，返回 `duplicate`，这正好演示进程内去重。该脚本只用于本机自测，不能当作验签、允许名单或持久去重的证明。

## 文件职责

1. `core.py` 提供 Settings、严格结果模式、评分计算、输入限制与模型适配。模型名称由调用方配置，不固定账号可用模型；URL为阿里云百炼兼容接口示例，调用真实服务前核对地区和模型支持。
2. `webhook.py` 由调用方传入回调创建应用。回调须完成指定提交读取、审查结果保存和评论发布才可返回；测试仅模拟此约定。回调失败记 failed，成功记 published；生产系统应进一步分开审查和发布状态。
3. `tests/` 检查缺失配置、结果类型与范围、位置映射、模型错误、验签、事件分派、仓库限制和进程内重复投递。TestClient等待后台回调，不适合证明提前响应的真实耗时。
4. `ci.yml` 是从书籍仓库根目录运行的工作流模板。复制到 `.github/workflows/ch09-contracts.yml` 后才会触发 Actions；这里未安装或远程执行。
5. `local_demo.py` 是回环地址上的入口自测脚本，`serve` 起服务、`ping` 与 `pr` 按 GitHub 的格式签名投递。它只包含一条打印型回调，运行输出的 HTTP 状态可用于确认入口是否收下事件。

## 完整系统的后续任务

1. 按正文规约实现 GitHub 读取、变更行解析、提交版本核对、普通评论回写与发布幂等。
2. 实现数据库、持久队列、恢复和鉴权查询，再接入页面。当前内存去重不支持重启或多进程，也未处理不同投递编号指向同一提交的去重。
3. 把回调审查失败与评论发布失败细分；保存结果后只重试回写，不能重复调用模型。
4. 在受控环境验证 HTTPS 回调、真实模型与真实 PR，记录证据。提示注入提醒不等于安全证明，待审代码不得执行，模型无工具权限。
5. 对队列和记录设置保留期限、容量限制与限流。当前练习对单个请求限制1MB，但无总体资源治理，不应直接公开。

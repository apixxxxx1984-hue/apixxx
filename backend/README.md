# AdGen Backend (FastAPI)

这是一个示例后端项目，提供一个 `/api/generate` 接口，用于接收商品信息并返回广告文案与设计建议。

主要功能：
- 快速启动的 FastAPI 应用
- 一个示例 `claude_client`，在没有 API key 时返回 mock 数据
- 单元测试示例

快速上手：
1. 创建虚拟环境并安装依赖：

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

2. 运行项目：

```bash
uvicorn app.main:app --reload --port 8000
```

3. 示例请求：

```bash
curl -X POST http://127.0.0.1:8000/api/generate -H "Content-Type: application/json" -d '{"product_name":"时尚运动鞋","category":"鞋子","selling_points":["轻量","防滑"]}'
```

将来步骤：替换 `claude_client` 的 mock 部分为 Anthropic/Claude 的真实调用（设置 `ANTHROPIC_API_KEY` 环境变量）。

使用真实 Claude 的说明：

1. 安装依赖（其中包含 `anthropic` 客户端）：

```bash
pip install -r requirements.txt
```

2. 设置环境变量（在 Windows PowerShell 中示例）：

```powershell
$env:ANTHROPIC_API_KEY = "sk-..."
$env:ANTHROPIC_MODEL = "claude-3-sonnet-20240229"
```

3. 启动服务并发起请求，接口会尝试解析模型返回的 JSON 输出并在解析失败时回退到 mock 响应。

示例请求（指定风格）：

```bash
curl -X POST http://127.0.0.1:8000/api/generate -H "Content-Type: application/json" -d '{"product_name":"时尚运动鞋","category":"鞋子","selling_points":["轻量","防滑"], "style": "promotional"}'
```
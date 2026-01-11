# 前端联调（Mock 模式）

下面说明如何在本地使用 mock 后端进行前端联调与验证：

前提：后端服务在 `backend` 目录下，并已创建并激活虚拟环境 `.venv`，运行依赖已安装（参考 `backend/README.md`）。

1. 启动后端（可选，demo 脚本不需要单独启动服务）：

```bash
cd backend
. .\.venv\Scripts\Activate
uvicorn app.main:app --reload --port 8000
```

2. 使用 demo 脚本直接发起请求（无需启动服务器）：

```bash
cd backend
. .\.venv\Scripts\Activate
python demo_generate.py
```

此脚本会发起两次请求（`professional` 和 `promotional`），并打印响应的 JSON，可以用于核对前端显示逻辑。

3. 在前端运行 uni-app 开发服务（HBuilderX 或 CLI）：

在 `frontend` 目录内，确保 `API_BASE` 环境变量指向后端（默认 `http://localhost:8000`），然后启动调试：

```bash
cd frontend
npm install
# 使用你的 uni-app 开发工具或命令启动
```

4. 前端关键点核验：
- 确保 `AdGenerator.vue` 中发送的 `style` 字段（`professional` / `promotional`）包含在请求中。
- 验证预览区域正确解析 `data.taglines` 与 `data.design_suggestions` 并呈现样式。

如需我代为运行一次前端演示（录屏或生成截图），请授权我继续进行下一步（我会运行浏览器/打包步骤并将结果保存为截图）。
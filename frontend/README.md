# AdGen Frontend (uni-app)

这是一个使用 `uni-app` 的前端骨架示例，包含一个页面 `index`，用于：
- 上传图片（或输入图片 URL）
- 输入商品名称、分类、卖点
- 选择背景颜色与字体搭配
- 预览生成的广告草稿
- 选择生成风格（**专业风** / **促销风**）并调用后端 `/api/generate` 接口获取 AI 生成的文案与设计建议

运行说明（开发）:
1. 在 `frontend` 目录下安装依赖并用 HBuilderX 或 CLI 运行

```bash
cd frontend
npm install
# 使用 HBuilderX 运行或按你常用的 uni-app 构建流程
```

注意：示例默认后端运行在 `http://localhost:8000`，如需跨域配置请参考 `backend/app/main.py` 的 CORS 配置。
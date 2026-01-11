from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import GenerateRequest, GenerateResponse
from app.claude_client import generate_ad_creatives

app = FastAPI(title="AdGen API")

# 开发阶段允许所有来源的跨域请求（上线请限制来源）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/api/generate")
def generate_endpoint(req: GenerateRequest):
    try:
        data = generate_ad_creatives(
            req.product_name,
            req.category,
            req.selling_points or [],
            req.image_url,
            style=(req.style or "professional")
        )
        return {"success": True, "data": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

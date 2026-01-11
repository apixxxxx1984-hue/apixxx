from fastapi.testclient import TestClient
from app.main import app
import json

client = TestClient(app)

payloads = [
    {
        "product_name": "时尚运动鞋",
        "category": "鞋子",
        "selling_points": ["轻量", "防滑"],
        "image_url": None,
        "style": "professional"
    },
    {
        "product_name": "限时促销手袋",
        "category": "皮包",
        "selling_points": ["大减价", "热门款"],
        "image_url": None,
        "style": "promotional"
    }
]

for p in payloads:
    print("\n=== Request (style=%s) ===" % p["style"])
    r = client.post('/api/generate', json=p)
    print('status_code:', r.status_code)
    try:
        print(json.dumps(r.json(), ensure_ascii=False, indent=2))
    except Exception as e:
        print('Failed to parse response JSON:', e)
        print('raw:', r.text)

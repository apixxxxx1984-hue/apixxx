from pydantic import BaseModel
from typing import List, Optional

class GenerateRequest(BaseModel):
    product_name: str
    category: str
    selling_points: Optional[List[str]] = []
    image_url: Optional[str] = None
    style: Optional[str] = "professional"  # 可选值: "professional", "promotional"

class GenerateResponse(BaseModel):
    taglines: List[str]
    design_suggestions: dict

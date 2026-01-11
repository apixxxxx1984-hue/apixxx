import os
import json
import re
import logging
from typing import List, Dict, Any, Optional

# 使用 Anthropic Python SDK (当设置了 ANTHROPIC_API_KEY 时)
# 安全提示：请把 ANTHROPIC_API_KEY 放在环境变量中而不是源码中。

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-3-sonnet-20240229")
ANTHROPIC_TEMPERATURE = float(os.getenv("ANTHROPIC_TEMPERATURE", "0.0"))
ANTHROPIC_MAX_TOKENS = int(os.getenv("ANTHROPIC_MAX_TOKENS", "400"))

logger = logging.getLogger(__name__)


from app.prompts import build_prompt

# 注意：现在 build_prompt 在 app.prompts 中实现，支持 style 参数（"professional" 或 "promotional"）


def _extract_json_from_text(text: str) -> Any:
    """尝试从模型返回的文本中提取 JSON 对象或数组，并返回解析后的 Python 对象。"""
    # 快速尝试：直接加载
    try:
        return json.loads(text)
    except Exception:
        pass

    # 尝试匹配第一个 JSON 对象或数组
    obj_match = re.search(r"(\{(?:.|\n)*\}|\[(?:.|\n)*\])", text)
    if obj_match:
        chunk = obj_match.group(1)
        try:
            return json.loads(chunk)
        except Exception:
            # 尝试修复常见问题（例如使用单引号、末尾逗号）
            try:
                fixed = chunk.replace("'", '"')
                fixed = re.sub(r",\s*}\s*", "}", fixed)
                fixed = re.sub(r",\s*\]\s*", "]", fixed)
                return json.loads(fixed)
            except Exception:
                pass

    raise ValueError("无法解析模型输出为 JSON")


def _normalize_output(raw: Dict[str, Any], product_name: str) -> Dict[str, Any]:
    # 保证返回结构包含 taglines（长度3）与 design_suggestions
    taglines = raw.get("taglines") if isinstance(raw.get("taglines"), list) else None
    if not taglines:
        # 生成兜底文案
        taglines = [f"{product_name}，轻松搭配", "品质与颜值兼得", "时尚舒适，随时出街"]
    # 只保留前三条并确保不超过 20 字
    def trim_tag(t):
        s = t.strip()
        return s if len(s) <= 20 else s[:20]
    taglines = [trim_tag(t) for t in taglines][:3]

    design = raw.get("design_suggestions") if isinstance(raw.get("design_suggestions"), dict) else {}
    # 保证一些基本字段
    design.setdefault("background_colors", ["#FFFFFF", "#F6F6F6", "#FFD9DA"])
    design.setdefault("font_pairs", [{"title": "黑体", "body": "宋体"}, {"title": "无衬线", "body": "衬线"}])
    design.setdefault("layout", "主图左侧，文案右上角，CTA 右下角")

    return {"taglines": taglines, "design_suggestions": design}


def generate_ad_creatives(product_name: str, category: str, selling_points: List[str], image_url: Optional[str] = None, style: str = "professional") -> Dict[str, Any]:
    prompt = build_prompt(product_name, category, selling_points, style=style)

    # 开发阶段或未配置 KEY 时，返回 mock 数据以保证稳定性与可测试性
    current_key = os.getenv('ANTHROPIC_API_KEY')
    if not current_key:
        logger.debug("ANTHROPIC_API_KEY 未配置，使用 mock 响应")
        return _normalize_output({
            "taglines": [f"{product_name}，轻盈时尚", "高性价比，值得拥有", "潮流必备，舒适耐穿"],
            "design_suggestions": {
                "background_colors": ["#FFFFFF", "#F6F6F6", "#FFD9DA"],
                "font_pairs": [{"title": "黑体", "body": "宋体"}, {"title": "无衬线", "body": "衬线"}],
                "layout": "主图左侧，文案右上角，CTA 右下角"
            }
        }, product_name)

    try:
        # 在函数内部导入 anthropic，避免模块导入失败影响不使用 API 的开发者
        from anthropic import Anthropic

        # 运行时读取环境变量，便于测试用 monkeypatch 动态替换
        temp = float(os.getenv('ANTHROPIC_TEMPERATURE', str(ANTHROPIC_TEMPERATURE)))
        max_tokens = int(os.getenv('ANTHROPIC_MAX_TOKENS', str(ANTHROPIC_MAX_TOKENS)))
        client = Anthropic(api_key=current_key)
        response = client.completions.create(
            model=os.getenv('ANTHROPIC_MODEL', ANTHROPIC_MODEL),
            prompt=prompt,
            max_tokens=max_tokens,
            temperature=temp,
        )

        # Anthropic SDK 的响应字段可能是 completion
        text = getattr(response, "completion", None) or response
        if isinstance(text, dict) and "completion" in text:
            text = text["completion"]
        if not isinstance(text, str):
            text = str(text)

        # 解析模型输出
        parsed = _extract_json_from_text(text)
        normalized = _normalize_output(parsed, product_name)
        return normalized

    except Exception as e:
        logger.exception("调用 Anthropic/Claude 失败，使用兜底 mock 响应：%s", e)
        # 兜底返回，确保 API 不会因为第三方调用问题而导致 500
        return _normalize_output({}, product_name)

from typing import List


def _common_instructions() -> str:
    return (
        "请只输出有效 JSON（不要添加其它说明）。JSON 格式：\n"
        "{\n  \"taglines\": [\"短文案1\", \"短文案2\", \"短文案3\"],\n  \"design_suggestions\": {\"background_colors\": [...], \"font_pairs\": [...], \"layout\": \"...\"}\n}\n"
        "要求：三条不超过20字的广告文案；design_suggestions 至少包含三个背景颜色和两个字体组合，并给出 layout 说明。"
    )


def build_prompt(product_name: str, category: str, selling_points: List[str], style: str = "professional") -> str:
    sp = "; ".join(selling_points) if selling_points else "无明显差异"
    if style == "promotional":
        header = (
            "你是一个广告营销专家，专注于为电商平台编写高转化的促销文案与视觉建议。"
            "请在文案中强调促销力度、紧迫感与优惠信息（例如：限时、立减、低至等）。"
        )
    else:
        # default to professional
        header = (
            "你是一个专业的电商广告文案与设计师，注重品牌调性与信息清晰传达。"
            "请生成简洁、有分量且适合商品展示页的文案与设计建议。"
        )

    prompt = (
        f"{header}\n"
        f"商品：{product_name}\n"
        f"类别：{category}\n"
        f"卖点：{sp}\n\n"
        f"{_common_instructions()}"
    )
    return prompt

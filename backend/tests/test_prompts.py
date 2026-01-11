from app.prompts import build_prompt


def test_build_prompt_professional_contains_professional_hint():
    p = build_prompt("TestProduct", "Category", ["sp1"], style="professional")
    assert "专业" in p or "信息清晰" in p
    assert "JSON" in p


def test_build_prompt_promotional_contains_promotional_hint():
    p = build_prompt("FlashSale", "Category", ["sp1"], style="promotional")
    assert "促销" in p or "限时" in p
    assert "JSON" in p

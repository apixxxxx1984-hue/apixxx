from app.claude_client import _extract_json_from_text, generate_ad_creatives
import pytest


def test_extract_json_simple():
    text = '{"taglines": ["a","b","c"], "design_suggestions": {"background_colors":["#fff"]}}'
    parsed = _extract_json_from_text(text)
    assert isinstance(parsed, dict)
    assert parsed["taglines"] == ["a", "b", "c"]


def test_extract_json_embedded():
    text = "Some intro text. {\"taglines\": [\"x\",\"y\"], \"design_suggestions\": {}} End text"
    parsed = _extract_json_from_text(text)
    assert parsed["taglines"] == ["x", "y"]


def test_generate_mock_when_no_api_key(monkeypatch):
    # Ensure that when ANTHROPIC_API_KEY is not set, we get a mock response with 3 taglines
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    res = generate_ad_creatives("TestProduct", "TestCat", ["sp1", "sp2"], None)
    assert "taglines" in res
    assert len(res["taglines"]) == 3

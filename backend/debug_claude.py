import sys, types
from app.claude_client import generate_ad_creatives

class DummyCompletion:
    def __init__(self, text):
        self.completion = text

class DummyClient:
    def __init__(self, api_key=None):
        self.api_key = api_key
    class completions:
        @staticmethod
        def create(model, prompt, max_tokens, temperature):
            text = '{"taglines": ["促销价仅需99元","限时抢购，立减50","买一送一，手慢无"], "design_suggestions": {"background_colors":["#FFEE00","#FF6B6B","#FFFFFF"], "font_pairs":[{"title":"Impact","body":"Arial"}], "layout":"左图右文"}}'
            return DummyCompletion(text)

fake_module = types.SimpleNamespace(Anthropic=lambda api_key=None: DummyClient(api_key))
sys.modules['anthropic'] = fake_module
res = generate_ad_creatives("SaleShoes","Shoes", ["lightweight"], None, style='promotional')
print('RESULT:', res)

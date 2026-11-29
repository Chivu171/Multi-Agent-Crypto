import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIETNAMESE = re.compile("[ạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựđĐ]")
DUMP = """
import datetime, json
from utils import prompts, specialist_response, grounding
from agents.debate_agent import DebateAgent, FLIP_TASK_NOTE
t = datetime.datetime(2023, 10, 2, tzinfo=datetime.timezone.utc)
print(json.dumps([prompts.FINANCIAL_AGENT_PROMPT, prompts.MARKET_AGENT_PROMPT, prompts.SENTIMENT_AGENT_PROMPT,
                  prompts.CONFLICT_ANALYZER_PROMPT, prompts.forecast_note("BTC", t),
                  specialist_response.SPECIALIST_SYSTEM_PROMPT, specialist_response.SPECIALIST_REVIEW_PROMPT,
                  specialist_response.RETRY_NOTE, grounding.GROUNDING_SYSTEM_PROMPT, grounding.REVIEW_SYSTEM_PROMPT,
                  grounding.render_claims([{"type": "fact", "text": "x", "citations": [{"evidence_id": "E001"}]}]),
                  FLIP_TASK_NOTE, DebateAgent.AGENT_ROLES], ensure_ascii=False))
"""


def prompts_in(lang):
    env = {**os.environ, "PROMPT_LANG": lang, "OPENAI_API_KEY": os.environ.get("OPENAI_API_KEY", "test")}
    out = subprocess.run([sys.executable, "-c", DUMP], cwd=ROOT, env=env, capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def test_english_prompts_contain_no_vietnamese():
    text = json.dumps(prompts_in("en"), ensure_ascii=False)
    assert not VIETNAMESE.search(text) and "Vietnamese" not in text


def test_default_prompts_stay_vietnamese():
    assert prompts_in("vi") != prompts_in("en")
    assert "Write descriptive text in Vietnamese" in prompts_in("vi")[5]

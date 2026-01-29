"""raw_news.md を読み込み、Claude APIでワダイ風台本を生成する."""

import os
import sys
from pathlib import Path

import anthropic


RAW_NEWS_PATH = Path(__file__).parent / "raw_news.md"
PROMPT_TEMPLATE_PATH = Path(__file__).parent / "prompt_template.txt"
OUTPUT_PATH = Path(__file__).parent / "scripts" / "latest_script.txt"


def load_text(path: Path) -> str:
    if not path.exists():
        print(f"ファイルが見つかりません: {path}")
        sys.exit(1)
    return path.read_text(encoding="utf-8")


def generate_script() -> None:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ANTHROPIC_API_KEY が設定されていません。")
        sys.exit(1)

    news_text = load_text(RAW_NEWS_PATH)
    prompt_template = load_text(PROMPT_TEMPLATE_PATH)

    user_message = f"{prompt_template}\n\n---\n以下が本日のニュースです:\n\n{news_text}"

    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        messages=[{"role": "user", "content": user_message}],
    )

    script_text = message.content[0].text

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(script_text, encoding="utf-8")
    print(f"台本を生成しました: {OUTPUT_PATH}")


if __name__ == "__main__":
    generate_script()

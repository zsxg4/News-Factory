"""Google News RSSからお金関連ニュースを取得し raw_news.md に保存する."""

import feedparser
import urllib.parse
from datetime import datetime
from pathlib import Path


KEYWORDS = ["2026 増税", "金価格 予想"]
RAW_NEWS_PATH = Path(__file__).parent / "raw_news.md"


def build_rss_url(keyword: str) -> str:
    """Google News RSS URLを構築する."""
    encoded = urllib.parse.quote(keyword)
    return f"https://news.google.com/rss/search?q={encoded}&hl=ja&gl=JP&ceid=JP:ja"


def load_existing_links() -> set[str]:
    """既存 raw_news.md から記事リンクを抽出して重複排除に使う."""
    if not RAW_NEWS_PATH.exists():
        return set()
    text = RAW_NEWS_PATH.read_text(encoding="utf-8")
    links = set()
    for line in text.splitlines():
        # Markdown link format: [title](url)
        if "](http" in line:
            start = line.find("](") + 2
            end = line.find(")", start)
            if start > 1 and end > start:
                links.add(line[start:end])
    return links


def fetch_news() -> list[dict]:
    """全キーワードのRSSを取得し、新着記事リストを返す."""
    existing_links = load_existing_links()
    articles = []

    for keyword in KEYWORDS:
        url = build_rss_url(keyword)
        feed = feedparser.parse(url)
        for entry in feed.entries:
            link = entry.get("link", "")
            if link and link not in existing_links:
                articles.append(
                    {
                        "title": entry.get("title", "（タイトルなし）"),
                        "link": link,
                        "published": entry.get("published", "不明"),
                        "keyword": keyword,
                    }
                )
                existing_links.add(link)

    return articles


def save_news(articles: list[dict]) -> None:
    """記事を raw_news.md に追記する."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    if not RAW_NEWS_PATH.exists():
        RAW_NEWS_PATH.write_text(
            "# お金関連ニュース\n\n自動取得されたニュース一覧です。\n\n",
            encoding="utf-8",
        )

    lines = [f"\n## 取得日時: {now}\n\n"]
    for art in articles:
        lines.append(f"- **[{art['keyword']}]** [{art['title']}]({art['link']})")
        lines.append(f"  - 公開日: {art['published']}\n")

    with open(RAW_NEWS_PATH, "a", encoding="utf-8") as f:
        f.writelines(line + "\n" for line in lines)


def main() -> None:
    articles = fetch_news()
    if articles:
        save_news(articles)
        print(f"{len(articles)} 件の新着ニュースを取得しました。")
    else:
        print("新着ニュースはありません。")


if __name__ == "__main__":
    main()

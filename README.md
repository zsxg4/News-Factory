# News-Factory

Google News RSSからお金関連ニュースを自動取得し、Claude APIで「ワダイ風台本」を生成するシステム。

## セットアップ

### 1. リポジトリをクローン

```bash
git clone https://github.com/<YOUR_USERNAME>/News-Factory.git
cd News-Factory
```

### 2. GitHub Secretsの設定

リポジトリの **Settings > Secrets and variables > Actions** で以下を追加:

| Secret名 | 値 |
|---|---|
| `ANTHROPIC_API_KEY` | AnthropicのAPIキー |

### 3. ローカル実行（ニュース取得のみ）

```bash
pip install -r requirements.txt
python fetch_news.py
```

`raw_news.md` にニュースが書き込まれます。

### 4. GitHub Actions

- **自動実行**: 毎朝8時（JST）に自動でニュース取得＋台本生成
- **手動実行**: Actions タブから `workflow_dispatch` で手動トリガー可能

## ファイル構成

| ファイル | 役割 |
|---|---|
| `fetch_news.py` | Google News RSSからニュース取得 |
| `generate_script.py` | Claude APIで台本生成 |
| `prompt_template.txt` | 台本生成用プロンプト |
| `raw_news.md` | 取得したニュース一覧 |
| `scripts/latest_script.txt` | 生成された台本 |

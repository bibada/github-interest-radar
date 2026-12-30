# GitHub Interest Radar — 興味に合う週刊ダイジェスト

**興味を、次のオープンソースとの出会いに。**

[English](../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

興味のあるテーマに合う、最近活動している GitHub プロジェクトを探し、Markdown・HTML・JSON の週刊ダイジェストを生成します。ローカルでも、GitHub Actions による定期実行でも利用できます。

**Python 3.11+ · サードパーティの実行時依存関係なし · Windows / macOS / Linux · MIT**

[最新の実データによるダイジェスト](../reports/latest.md) · [デモを見る](../examples/demo-report.md)

## できること

- テーマ、キーワード、主要なプログラミング言語、Star 数、最近の活動で絞り込み。
- テーマをまたぐ重複を除き、各テーマから順番に選出。
- 元のリンクと紹介文、選択した表示言語での選出理由を各項目に掲載。
- HTML レポートで検索、テーマ別の絞り込み、ブラウザー内のお気に入り保存。
- Star の変化は実際の観測間隔を表示。初回は週間増加数を推定しません。

## まず試す

Python 3.11+ と Git をインストールしてから実行します。

```console
git clone https://github.com/bibada/github-interest-radar.git
cd github-interest-radar
python radar.py --demo --open
```

Windows では demo.bat をダブルクリックしても試せます。デモの Star 数・日時・リポジトリ ID は合成データです。リンク先は実在しますが、現在の人気を示すものではありません。デモの履歴は本番用と分離されます。

**ドキュメントと HTML レポートは 8 言語に対応しています。** ページ上部で言語を切り替えると、選出理由、日時、数値の表示も変わります。ブラウザーは保存機能が使える場合に選択を記憶します。紹介文、独自のタイトルとテーマ名は原文を保持します。CLI メッセージと Markdown 版は現在も中国語です。

[実データのオンライン版](https://bibada.github.io/github-interest-radar/) · [オンラインデモ](https://bibada.github.io/github-interest-radar/demo.html) · [公開設定の説明（英語）](ONLINE.md)

オンライン版は取得日時付きのスナップショットです。デモは合成データであることを明示します。検索、絞り込み、お気に入り、言語切り替えはブラウザー内で処理し、利用者のトークンや新たな GitHub API 検索は不要です。

## 自分用のダイジェストを作る

config.json 全体を以下で置き換えるか、既存ファイルの該当項目を編集します。

```json
{
  "title": "私の GitHub ダイジェスト",
  "interests": [
    {
      "name": "AI ツール",
      "query": "topic:ai"
    },
    {
      "name": "開発支援",
      "query": "topic:developer-tools"
    },
    {
      "name": "自動化",
      "query": "topic:automation"
    }
  ],
  "language": "",
  "min_stars": 100,
  "active_days": 90,
  "max_items": 10,
  "candidates_per_interest": 30,
  "exclude_seen": false,
  "exclude_repos": []
}
```

language は Python などの主要なプログラミング言語を絞り込む設定で、表示言語ではありません。exclude_seen を true にすると、過去に紹介したプロジェクトを除外できます。

```console
python radar.py --open
```

## 出力ファイル

| ファイル | 用途 |
| --- | --- |
| `reports/latest.md` | GitHub 上で読む最新号 |
| `reports/latest.html` | ダウンロードして検索・絞り込み・お気に入りを利用 |
| `reports/latest.json` | ほかのツールで使える構造化データ |
| `data/history.json` | Star の観測履歴と紹介済みプロジェクトの ID |

お気に入りは現在のブラウザーにのみ保存されます。GitHub の Star や他の端末とは同期されず、ローカルファイルの保存制限を受ける場合があります。

## 毎週の自動実行

1. このリポジトリを Fork し、config.json を編集します。
2. Actions → Weekly Interest Radar を開き、必要ならワークフローを有効にして Run workflow を選びます。
3. GitHub が提供する GITHUB_TOKEN を使い、レポートと観測履歴を自動でコミットします。

毎週月曜 01:17 UTC、つまり日本時間 10:17 に実行を予約します。実行が遅れる場合があり、リポジトリのポリシーやブランチ保護で自動コミットが拒否されることがあります。

候補は GitHub Search から、テーマごとに更新順の最初の 1 ページだけを取得します。公式 Trending ランキングではありません。累計 Star、直近の push、テーマとの一致を参考にし、テーマごとに順番に選びます。Star の変化は実際の観測に基づき、比較間隔を明示します。

## 詳細と参加方法

[選出方法の詳細（英語）](../README.md#how-selection-works) · [詳しい操作ガイド（中国語）](guide.zh-CN.md)

翻訳の改善、再現手順のある不具合報告、小さな改善の提案を歓迎します。

[コントリビューションガイド](../CONTRIBUTING.md) · [不具合や改善案を送る](https://github.com/bibada/github-interest-radar/issues/new/choose)

[MIT](../LICENSE). コードは MIT ライセンスです。参照先のプロジェクトとメタデータには、それぞれのライセンスが適用されます。

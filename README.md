# PDF to Markdown Converter

Azure Document Intelligence を使用して PDF ファイルから Markdown を抽出するコンソールアプリケーションです。

## 機能

- `input` フォルダ内の PDF ファイルを自動的に検出
- Azure Document Intelligence のレイアウト解析を使用して PDF を解析
- 抽出した Markdown を `output` フォルダに保存
- バッチ処理に対応

## セットアップ

### 1. 必要なパッケージのインストール

```bash
pip install -r requirements.txt
```

### 2. Azure Document Intelligence リソースの作成

Azure ポータルで Document Intelligence リソースを作成し、以下の情報を取得してください:
- エンドポイント URL
- API キー

### 3. 環境変数の設定

`.env.example` ファイルを `.env` にコピーし、実際の値を設定してください:

```bash
cp .env.example .env
```

`.env` ファイルを編集:

```env
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://your-resource-name.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=your_api_key_here
```

## 使い方

1. PDF ファイルを `input` フォルダに配置
2. VSCode からアプリケーションをデバッグ実行
3. 変換された Markdown ファイルが `output` フォルダに生成されます

## フォルダ構成

```
PDFtoMarkdown/
├── main.py              # メインプログラム
├── requirements.txt     # Python 依存パッケージ
├── .env                 # 環境変数 (要作成)
├── .env.example         # 環境変数のテンプレート
├── input/               # PDF ファイルの入力フォルダ
└── output/              # Markdown ファイルの出力フォルダ
```

## 技術仕様

- **使用言語**: Python 3.8+
- **使用ライブラリ**: Azure AI Document Intelligence SDK
- **解析モデル**: prebuilt-layout (レイアウト解析)
- **出力形式**: Markdown

## 注意事項

- Azure Document Intelligence の利用には Azure サブスクリプションが必要です
- API 使用量に応じて課金が発生します
- 大容量の PDF や複雑なレイアウトの場合、処理に時間がかかる場合があります

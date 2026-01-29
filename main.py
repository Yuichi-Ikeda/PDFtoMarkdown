"""
PDF to Markdown Converter using Azure Document Intelligence
"""
import os
from pathlib import Path
from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest


def get_azure_credentials():
    """
    Azure Document Intelligence の認証情報を環境変数から取得します。
    
    必要な環境変数:
    - AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT: Document Intelligence のエンドポイント URL
    - AZURE_DOCUMENT_INTELLIGENCE_KEY: Document Intelligence の API キー
    """
    endpoint = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT")
    key = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")
    
    if not endpoint or not key:
        raise ValueError(
            "環境変数 AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT と "
            "AZURE_DOCUMENT_INTELLIGENCE_KEY を設定してください。"
        )
    
    return endpoint, key


def convert_pdf_to_markdown(pdf_path: Path, output_path: Path, client: DocumentIntelligenceClient):
    """
    PDF ファイルを Document Intelligence で読み取り、Markdown 形式で出力します。
    
    Args:
        pdf_path: 入力 PDF ファイルのパス
        output_path: 出力 Markdown ファイルのパス
        client: Document Intelligence クライアント
    """
    print(f"処理中: {pdf_path.name}")
    
    try:
        # PDF ファイルを読み込み
        with open(pdf_path, "rb") as f:
            f.seek(0)
            pdf_content = f.read()
        
        # Document Intelligence でレイアウト解析を実行
        # output_content_format パラメータで Markdown 形式を指定
        poller = client.begin_analyze_document(
            model_id="prebuilt-layout",
            body=AnalyzeDocumentRequest(bytes_source=pdf_content),
            output_content_format="markdown"
        )
        
        # 解析結果を取得
        result = poller.result()
        
        # Markdown コンテンツを取得して出力
        if hasattr(result, 'content') and result.content:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(result.content)
            print(f"✓ 完了: {output_path.name}")
        else:
            print(f"✗ エラー: {pdf_path.name} - コンテンツが取得できませんでした")
            
    except Exception as e:
        print(f"✗ エラー: {pdf_path.name} - {str(e)}")


def main():
    """
    メイン処理: input フォルダの PDF ファイルを処理し、output フォルダに Markdown を出力
    """
    # ディレクトリパスの設定
    script_dir = Path(__file__).parent
    input_dir = script_dir / "input"
    output_dir = script_dir / "output"
    
    # output ディレクトリが存在しない場合は作成
    output_dir.mkdir(exist_ok=True)
    
    # Azure Document Intelligence クライアントの初期化
    try:
        endpoint, key = get_azure_credentials()
        client = DocumentIntelligenceClient(
            endpoint=endpoint,
            credential=AzureKeyCredential(key)
        )
    except ValueError as e:
        print(f"エラー: {e}")
        return
    
    # input フォルダ内の PDF ファイルを列挙
    pdf_files = list(input_dir.glob("*.pdf"))
    
    if not pdf_files:
        print(f"警告: {input_dir} に PDF ファイルが見つかりません。")
        return
    
    print(f"{len(pdf_files)} 個の PDF ファイルを処理します。\n")
    
    # 各 PDF ファイルを処理
    for pdf_path in pdf_files:
        # 出力ファイル名を生成 (拡張子を .md に変更)
        output_path = output_dir / f"{pdf_path.stem}.md"
        
        # PDF を Markdown に変換
        convert_pdf_to_markdown(pdf_path, output_path, client)


if __name__ == "__main__":
    main()

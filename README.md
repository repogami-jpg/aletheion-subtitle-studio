# Aletheion Subtitle & Summarizer Studio

**ローカル AI（PLaMo-3 / Gemma-4）で、タイムスタンプ付きテキストから SRT / VTT 字幕と要約・記事下書きを一括生成するデスクトップアプリです。**

[English README](README.en.md)

## デモ（スクリーンショット / GIF 差し替え枠）
<!-- ここに 10 秒程度のデモ GIF またはスクリーンショットを配置してください -->
`![Demo](docs/demo.gif)`

## 特徴
- API キー不要・完全ローカル動作（プライバシー保護）
- `開始-終了|テキスト` 形式および 1 行 1 セリフ形式の自動パース
- **SRT / VTT 字幕生成** と **要約・記事下書き生成** を 1 画面で完結
- 生成結果をファイル保存可能（`.srt` / `.vtt` / `.md` / `.txt`）

## 1 クリック起動
```text
run_all.bat
```
（共通サーバーを自動起動してから GUI を開きます）

## 動作環境
- Python 3.10+（追加パッケージ不要：`tkinter` 標準）
- Aletheion Suite Core Server（`http://127.0.0.1:8080`）
- 既存 Aletheion 側のローカル LLM（PLaMo-3 `:5001` または Gemma-4 `:5002`）

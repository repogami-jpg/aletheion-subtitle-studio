<div align="center">

# 🎬 Aletheion Subtitle Studio

**100% ローカル AI で、タイムスタンプ付きテキストから SRT / VTT 字幕・要約・記事下書きを一括生成するデスクトップアプリ**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Local LLM](https://img.shields.io/badge/LLM-PLaMo--3%20%2F%20Gemma--4-0ea5e9)
![License](https://img.shields.io/badge/License-MIT-22c55e)

[English README](README.en.md)

<br/>

![Demo](docs/real_demo.gif)

</div>

---

## ✨ 特徴

- **完全ローカル・API課金ゼロ**: クラウド API キー不要。動画テキストや原稿を外部に送信しません。
- **2つの入力形式に対応**: `開始-終了|テキスト` の精密指定と、1行1セリフの自動タイムスタンプ割り当て。
- **SRT / VTT 同時出力**: 動画編集ソフト・YouTube にそのまま使える字幕フォーマットを生成。
- **要約・記事下書きまで一気通貫**: 字幕だけでなく、動画の要点整理・レポート下書きもワンクリック。
- **追加 GUI パッケージ不要**: Python 標準の `tkinter` で軽量・高速に起動。

## 📊 一般的なクラウドツールとの比較

| 項目 | クラウド字幕サービス | Aletheion Subtitle Studio |
|---|---|---|
| 月額料金 | 有料プラン（月数千円〜） | **0円（完全無料）** |
| プライバシー | データを外部サーバーへ送信 | **PC内で完結** |
| 専門用語・口調制御 | 限定的 | **用語辞書・文脈指定に対応** |
| ネット接続 | 常時必須 | **モデル導入後はオフライン可** |

## 🚀 クイックスタート

### 1 クリック起動（Windows）
```text
run_all.bat
```
共通サーバー（`127.0.0.1:8080`）を自動起動してから GUI が開きます。

### 入力フォーマット例
```text
0.0-3.5|Welcome to this tutorial.
3.5-7.0|Today we will build a local AI app.
```

## 🔧 動作要件

- **OS**: Windows 10 / 11
- **Python**: 3.10 以上
- **バックエンド**: Aletheion Suite Core Server (`http://127.0.0.1:8080`)
- **ローカル LLM**: PLaMo-3 (`:5001`) または Gemma-4 (`:5002`)

## 🗺 ロードマップ

- [x] SRT / VTT 字幕自動生成 GUI
- [x] 要約・記事下書き生成連携
- [ ] 動画ファイル（MP4 / MKV）のドラッグ＆ドロップ自動文字起こし
- [ ] 字幕プレビュー＆タイムスタンプ微調整エディタ
- [ ] 配布用スタンドアロン `.exe` パッケージ

## 📄 ライセンス

MIT License

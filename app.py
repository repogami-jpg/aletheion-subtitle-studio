"""01_subtitle_summarizer: ローカル字幕（SRT/VTT）＆要約スタジオ（独立GUI）。

Aletheion Suite Core Server (http://127.0.0.1:8080) と連携し、
タイムスタンプ付きテキストから SRT / VTT 字幕と要約を一括生成する。
"""

from __future__ import annotations

import json
import tkinter as tk
import urllib.error
import urllib.request
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext, ttk

SERVER_URL = "http://127.0.0.1:8080"


def post_json(path: str, payload: dict) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        f"{SERVER_URL}{path}",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_lines_to_segments(raw: str) -> list[dict]:
    """入力テキストをシンプルなセグメント配列へ変換する。

    形式例:
      0.0-3.5|Hello everyone.
      または 1行1セリフ（自動で3秒間隔を割り当て）
    """
    segments: list[dict] = []
    cursor = 0.0
    for line in raw.splitlines():
        s = line.strip()
        if not s:
            continue
        if "|" in s and "-" in s.split("|", 1)[0]:
            ts_part, text = s.split("|", 1)
            try:
                start_s, end_s = ts_part.split("-", 1)
                start, end = float(start_s.strip()), float(end_s.strip())
                segments.append({"start": start, "end": end, "text": text.strip()})
                cursor = max(cursor, end)
                continue
            except ValueError:
                pass
        segments.append({"start": cursor, "end": cursor + 3.0, "text": s})
        cursor += 3.0
    return segments


class SubtitleSummarizerApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Aletheion 字幕（SRT/VTT）＆要約スタジオ")
        self.geometry("900x680")
        self._build_ui()

    def _build_ui(self) -> None:
        top = ttk.Frame(self, padding=10)
        top.pack(fill=tk.BOTH, expand=True)

        ttk.Label(top, text="原文（1行1セリフ、または「開始-終了|テキスト」）").pack(anchor=tk.W)
        self.input_box = scrolledtext.ScrolledText(top, height=10)
        self.input_box.pack(fill=tk.BOTH, expand=False, pady=4)
        self.input_box.insert("1.0", "0.0-3.5|Welcome to this tutorial.\n3.5-7.0|Today we will build a local AI app.\n")

        btn_row = ttk.Frame(top)
        btn_row.pack(fill=tk.X, pady=6)
        ttk.Button(btn_row, text="SRT / VTT 字幕を生成", command=self.run_subtitles).pack(side=tk.LEFT, padx=4)
        ttk.Button(btn_row, text="要約・記事下書きを生成", command=self.run_summary).pack(side=tk.LEFT, padx=4)
        ttk.Button(btn_row, text="出力を保存...", command=self.save_output).pack(side=tk.LEFT, padx=4)
        self.status_var = tk.StringVar(value="待機中")
        ttk.Label(btn_row, textvariable=self.status_var).pack(side=tk.RIGHT)

        ttk.Label(top, text="出力結果").pack(anchor=tk.W)
        self.output_box = scrolledtext.ScrolledText(top, height=16)
        self.output_box.pack(fill=tk.BOTH, expand=True, pady=4)

    def run_subtitles(self) -> None:
        raw = self.input_box.get("1.0", tk.END).strip()
        segments = parse_lines_to_segments(raw)
        if not segments:
            messagebox.showwarning("入力不足", "原文を入力してください。")
            return
        self.status_var.set("字幕生成中...")
        self.update_idletasks()
        try:
            res = post_json("/api/apps/dubbing", {"segments": segments, "target_lang": "ja"})
            self.output_box.delete("1.0", tk.END)
            self.output_box.insert("1.0", "=== SRT ===\n" + res.get("srt", "") + "\n=== VTT ===\n" + res.get("vtt", ""))
            self.status_var.set(f"完了 (LLM: {res.get('provider_used', '-')})")
        except urllib.error.URLError as exc:
            self.status_var.set("接続エラー")
            messagebox.showerror("接続エラー", f"コアサーバー ({SERVER_URL}) に接続できません。\n{exc}")
        except Exception as exc:
            self.status_var.set("エラー")
            messagebox.showerror("エラー", str(exc))

    def run_summary(self) -> None:
        raw = self.input_box.get("1.0", tk.END).strip()
        if not raw:
            messagebox.showwarning("入力不足", "原文を入力してください。")
            return
        self.status_var.set("要約生成中...")
        self.update_idletasks()
        try:
            res = post_json("/api/apps/research", {"text": raw, "target_lang": "ja", "template": "report"})
            points = "\n".join(f"- {p}" for p in res.get("key_points", []))
            out = f"## 要約\n{res.get('summary', '')}\n\n## 重要ポイント\n{points}\n\n## 記事下書き\n{res.get('article_draft', '')}"
            self.output_box.delete("1.0", tk.END)
            self.output_box.insert("1.0", out)
            self.status_var.set(f"完了 (LLM: {res.get('provider_used', '-')})")
        except urllib.error.URLError as exc:
            self.status_var.set("接続エラー")
            messagebox.showerror("接続エラー", f"コアサーバー ({SERVER_URL}) に接続できません。\n{exc}")
        except Exception as exc:
            self.status_var.set("エラー")
            messagebox.showerror("エラー", str(exc))

    def save_output(self) -> None:
        content = self.output_box.get("1.0", tk.END).strip()
        if not content:
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("SRT字幕", "*.srt"), ("VTT字幕", "*.vtt"), ("Markdown", "*.md"), ("テキスト", "*.txt")],
        )
        if path:
            Path(path).write_text(content, encoding="utf-8")
            messagebox.showinfo("保存完了", f"保存しました:\n{path}")


if __name__ == "__main__":
    SubtitleSummarizerApp().mainloop()

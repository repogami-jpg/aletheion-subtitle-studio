# Aletheion Subtitle & Summarizer Studio

**A local desktop GUI app that generates SRT/VTT subtitles, summaries, and article drafts using your local LLM (PLaMo-3 / Gemma-4).**

[日本語 README](README.md)

## Demo
<!-- Place a 10-second demo GIF or screenshot here -->
`![Demo](docs/demo.gif)`

## Features
- 100% local, zero cloud API fees, privacy-first
- Supports both `start-end|text` and plain line-by-line input
- One-window workflow for **SRT/VTT generation** and **summary/draft generation**
- Export results as `.srt`, `.vtt`, `.md`, or `.txt`

## One-Click Launch
```text
run_all.bat
```

## Requirements
- Python 3.10+ (uses standard `tkinter`)
- Aletheion Suite Core Server (`http://127.0.0.1:8080`)
- Local LLM server (PLaMo-3 `:5001` or Gemma-4 `:5002`)

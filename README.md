# Subshift

[中文](#中文) | [English](#english)

## 中文

字幕和聲音對不上時，把整份 SRT 字幕一次提早或延後。離線執行，不上傳檔案，也不會改到原檔。

### 使用

需要 Python 3.9 以上，不用安裝其他套件。下載 [subshift.py](subshift.py)，放在字幕旁邊。

字幕比聲音慢 1.2 秒時，用負數提早（單位是毫秒）

    python subshift.py movie.srt -1200

字幕太早出現時，用正數延後。例如晚半秒顯示

    python subshift.py movie.srt 500

結果寫到 `movie.shifted.srt`。

- 遇到同名的輸出檔會停止，不會覆寫。
- 只支援 UTF-8（含 BOM）。
- 完全移到零秒以前的段落會略過，跨過零秒的段落從零開始。
- 段落編號和換行格式都會保留。

### 測試

    python -m unittest

## English

Subshift moves every caption in an SRT file earlier or later when the subtitles are out of sync with the audio. It works offline, uploads nothing and leaves the original file untouched.

### Usage

Requires Python 3.9 or later. No other packages needed. Download [subshift.py](subshift.py) and put it next to your subtitle file.

If captions appear 1.2 seconds late, use a negative offset in milliseconds to move them earlier

    python subshift.py movie.srt -1200

If captions appear too early, use a positive offset. This delays them by half a second

    python subshift.py movie.srt 500

The result is written to `movie.shifted.srt`.

- Existing output files are never overwritten.
- Input must be UTF-8 (with or without BOM).
- Cues ending at or before zero are dropped. Negative start times are clipped to zero.
- Cue IDs and line endings are preserved.

### Tests

    python -m unittest

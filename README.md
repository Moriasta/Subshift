# Subshift

Shift SRT subtitles offline with Python 3.9+. No dependencies or uploads.

## 字幕提早或延後

下載 [subshift.py](subshift.py)，放在字幕旁邊。字幕比聲音慢 1.2 秒時，執行

    python subshift.py movie.srt -1200

字幕太早出現時，用正數。例如晚半秒顯示

    python subshift.py movie.srt 500

結果寫到 movie.shifted.srt。保留原檔，遇到同名輸出會停止。
只支援 UTF-8（含 BOM）。完全移到零秒以前的段落會略過，跨過零秒的段落從零開始。段落編號保留。

## English

Run the commands above with a signed offset in milliseconds. Negative moves captions earlier, positive moves them later. UTF-8 input only. The tool preserves the original file, cue IDs and line endings. It drops cues ending at or before zero and clips negative start times to zero. Existing outputs are never overwritten.

Run tests with `python -m unittest`.

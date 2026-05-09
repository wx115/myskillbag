---
name: youtube-transcript
description: Extract transcript text from YouTube videos by URL or video ID, with optional timestamp output.
---

# youtube-transcript

从 YouTube 视频提取字幕/文字稿。

## 用法

```bash
uv run ${SKILL_DIR}/scripts/get_transcript.py "<VIDEO_URL_OR_ID>"
uv run ${SKILL_DIR}/scripts/get_transcript.py "<VIDEO_URL_OR_ID>" --timestamps
```

## 支持的输入格式

- 标准 URL：`https://www.youtube.com/watch?v=VIDEO_ID`
- 短链接：`https://youtu.be/VIDEO_ID`
- 嵌入 URL：`https://www.youtube.com/embed/VIDEO_ID`
- 原始视频 ID：`VIDEO_ID`

## 输出

- 默认输出文件：`{VIDEO_ID}-transcript.txt`
- `--timestamps` 模式：每行格式为 `[MM:SS] 文本` 或 `[HH:MM:SS] 文本`
- 无时间戳模式：按完整段落整理，不在句子中间换行

## 注意事项

- 优先使用手动字幕，若无则使用自动生成字幕
- 视频必须开启字幕功能
- **字幕内容不得修改**，原样输出

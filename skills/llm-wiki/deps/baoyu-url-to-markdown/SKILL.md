---
name: baoyu-url-to-markdown
description: Convert web page URLs into clean Markdown using Chrome DevTools Protocol rendering, with support for dynamic content and optional media download.
---

# baoyu-url-to-markdown

将任意网页 URL 转换为干净的 Markdown 格式。通过 Chrome CDP（Chrome DevTools Protocol）渲染页面，支持动态内容。

## 用法

```bash
uv run ${SKILL_DIR}/scripts/main.ts "<URL>" [--download-media]
```

- `--download-media`：将图片/视频下载到本地 `imgs/`、`videos/` 目录

## 转换流程

1. 通过 Chrome CDP 渲染页面（需要 Chrome 在 9222 端口以调试模式运行）
2. 主管道：使用 Defuddle 提取正文 → 转换为 Markdown
3. 备用管道：legacy 转换器
4. 如两个管道都失败：调用托管 API

## Chrome 启动

如果 Chrome 未运行，脚本会尝试自动启动。也可以手动启动：

```bash
# macOS
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=9222 &

# Windows
"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222
```

## 首次使用设置

首次使用前，通过 EXTEND.md 完成环境配置（脚本会在缺少配置时提示）。

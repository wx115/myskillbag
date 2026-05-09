---
name: x-article-extractor
description: Extract X/Twitter content into structured Markdown, including long-form posts, threads, and individual tweets.
---

# x-article-extractor

提取 X（Twitter）内容为结构化 Markdown 文件，支持长文章、线程和单条推文。

## 用法

```bash
python3 ${SKILL_DIR}/scripts/extract_x_content.py "<内容>" '<metadata_json>' --category=<分类>
```

## 支持的内容类型

- X 长文章
- 推文线程
- 单条推文

## 分类体系

优先级：Skill > OpenClaw > OpenCode > Codex > Claude > 通用 AI 工具 > 未分类

## 保存路径

- 主路径：`~/Documents/内容生产系统/02-素材库/X文章库/{分类}/`
- 旧路径（兼容）：`~/Documents/知识库/`

## 功能

- AI 自动主题分类
- 自动更新内容索引
- 按分类保存到对应子目录

## 依赖

需要安装 `baoyu-danger-x-to-markdown`（外部工具，非本仓库内置）。

# Wiki Schema（知识库配置规范）

> 这个文件指导 AI 如何维护你的知识库。你和 AI 可以一起调整它。

## 知识库信息

- 主题：{{TOPIC}}
- 创建日期：{{DATE}}
- 语言：{{LANGUAGE}}
- 版本：1.1

## 目录结构

```
{{WIKI_ROOT}}/
├── raw/                    # 原始素材（AI 只读）
│   ├── articles/
│   ├── tweets/
│   ├── wechat/
│   ├── xiaohongshu/
│   ├── zhihu/
│   ├── pdfs/
│   ├── notes/
│   └── assets/
├── wiki/                   # 知识库（AI 写入）
│   ├── entities/
│   ├── topics/
│   ├── sources/
│   ├── comparisons/
│   └── synthesis/
├── index.md
├── log.md
└── .wiki-schema.md
```

## 页面命名规范

- 实体页：`wiki/entities/{名称}.md`
- 主题页：`wiki/topics/{主题}.md`
- 素材摘要：`wiki/sources/{日期}-{标题}.md`
- 对比分析：`wiki/comparisons/{主题}.md`
- 综合分析：`wiki/synthesis/{主题}.md`
- 原始素材 metadata / 存档页：`raw/.../{basename}-raw.md`（必须带 `-raw` 后缀，避免与 `wiki/sources/` 摘要页重名）

## 交叉引用规范

页面使用 `[[页面名]]` 语法做双向链接；素材引用：`[来源：标题](../sources/xxx.md)`。

## 处理规则

- 超过 1000 字：生成摘要页、提取 3-5 个关键概念、创建实体/主题页、更新 index 和 log。
- 不超过 1000 字：生成摘要、提取 1-3 个概念，缺失实体标记为 `[待创建]`。
- 禁止创建空白 `.md` 占位页（尤其是 0-byte 文件）来满足双链；缺失概念只能先在现有页面中标记为 `[待创建: [[概念名]]]`。
- `raw/` 下的原始素材存档页不得与 `wiki/sources/` 下的素材摘要页同名；若为 PDF metadata，统一使用 `-raw` 后缀。

## 查询与维护

查询流程：查阅 index.md → grep 搜索 → 综合回答 → 引用来源 → 可选保存为新页面。健康检查：抽查 10 个随机页面 + 最近更新页面，检查矛盾信息、孤立页面、缺失概念页、index 一致性。

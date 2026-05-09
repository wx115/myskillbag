---
name: add-reference
description: Add a PDF paper to a local reference library. Use when the user points to a local PDF file and wants to archive it with a standardized filename, copy it into a configured library directory, optionally ingest it into llm-wiki, and update an .xlsx reference index. Triggers include "add this paper", "add to references", "加入参考文献", "添加参考文献", "收录这篇论文", "归档论文", and PDF paths mentioned with a reference library.
---

# add-reference

将一篇 PDF 论文归档到本地参考文献库，并更新 `.xlsx` 索引。这个公开版不绑定具体实验室目录；用户可以用 `references/reference-library.config.example.json` 作为模板定义自己的 library root、索引路径、列名和分类。

## Script Directory

Scripts are located in `scripts/` relative to this `SKILL.md`.

`SKILL_DIR` = directory containing this `SKILL.md`  
Script path: `${SKILL_DIR}/scripts/update_index.py`

---

## Configuration

If the current workspace has a `reference-library.config.json`, read it before choosing destination paths. If not, use these defaults:

| Setting | Default |
|---|---|
| library root | `references/` |
| index path | `references/paper_index.xlsx` |
| filename format | `YYYY-ShortName-JournalAbbrev.pdf` |
| required index columns | `file_name`, `paper_title`, `directory`, `journal/conf`, `year`, `wiki` |

Use the example config in `references/reference-library.config.example.json` when the user wants a custom taxonomy or column mapping.

## Workflow

### Step 1 - Read the PDF

Use the available file-reading/PDF tools to read the PDF file specified by the user. Extract:

| Field | Notes |
|---|---|
| `paper_title` | Full title as it appears in the paper |
| `year` | Publication year (4 digits) |
| `journal_abbrev` | Abbreviated journal/conference name, using the table below |
| `short_name` | Tool/method name or a 2-4 word CamelCase abbreviation of the title |
| `directory` | Destination subdirectory, chosen from config if available |

**Journal abbreviation examples:**

| Full name | Abbrev |
|---|---|
| Nature Communications | NC |
| Nature Methods | NatMethods |
| Nature Biotechnology | NBT |
| Nature Chemical Engineering | NatChemEng |
| Cell | CELL |
| Science | Science |
| Communications Biology | CommsBiol |
| ACS Publications APSB | APSB |
| Digital Discovery | DigitalDiscovery |
| arXiv preprint | arXiv |
| bioRxiv preprint | bioRxiv |
| ICLR / NeurIPS / ICML | use conf acronym |
| ICLR Workshop | ICLRW |

### Step 2 - Determine filename and subdirectory

**Filename format:** `YYYY-ShortName-JournalAbbrev.pdf`

Examples: `2025-EVOLVEpro-Science.pdf`, `2026-MSTAR-arXiv.pdf`

Choose a destination subdirectory from `reference-library.config.json` if it exists. If no config exists or none of the configured directories fit, create a concise lowercase underscore directory such as `protein_engineering`, `natural_products`, or `ai_agents`.

### Step 3 - Copy the file

Copy the source PDF into the chosen library subdirectory:

```bash
cp "<source_path>" "<library_root>/<subdir>/<new_name>.pdf"
```

Confirm the copy succeeded before proceeding.

### Step 4 - Wiki ingestion

- If the user explicitly said "加入 wiki", "添加到 wiki", or "add to wiki": invoke the `llm-wiki` ingest workflow on `references/<subdir>/<new_name>.pdf`, then set `wiki = Y`.
- If the user explicitly said not to add it to the wiki: skip ingestion and set `wiki = N`.
- If the user did not mention wiki ingestion, ask: "要把这篇论文加入 wiki 吗？这会调用 llm-wiki ingest 生成 source 页面和相关 entity/topic 页面。" Wait for the answer before proceeding.

### Step 5 - Update the index

Install `openpyxl` if it is missing, then run from the workspace root:

```bash
python "${SKILL_DIR}/scripts/update_index.py" \
  --config "reference-library.config.json" \
  --file_name "<new_name>.pdf" \
  --title "<paper_title>" \
  --directory "<subdir>" \
  --journal "<journal_abbrev>" \
  --year <year> \
  --wiki <Y|N> \
  --date_added <YYYY-MM-DD>
```

Use `--xlsx "<index.xlsx>"` instead of `--config` when the user has no config file. `--date_added` defaults to today's date if omitted. `source` and `status` columns are left blank unless the user provides them.

Confirm success and report the final filename and subdirectory to the user.

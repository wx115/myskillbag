# myskillbag

Personal Codex skills for building a local wiki and maintaining a paper/reference library.

This repository follows the public `openai/skills` style: it is a skills repository, not a plugin package.

## Skills

| Skill | Purpose |
|---|---|
| `llm-wiki` | Build and maintain a local Markdown wiki from URLs, PDFs, files, text snippets, and social sources. |
| `add-reference` | Archive a PDF into a configurable local reference library and update an `.xlsx` index. |

`llm-wiki` keeps its helper skills under `skills/llm-wiki/deps/` to match the upstream layout.

## Install

Install both public skills with Codex's skill installer:

```bash
python <skill-installer>/scripts/install-skill-from-github.py \
  --repo wx115/myskillbag \
  --path skills/llm-wiki skills/add-reference
```

Restart Codex after installing new skills.

## Notes

- `add-reference` requires `openpyxl` when updating Excel indexes.
- `llm-wiki` is adapted from the MIT-licensed `sdyckjq-lab/llm-wiki-skill`, which is based on Andrej Karpathy's llm-wiki methodology.
- No personal wiki pages, PDFs, API keys, or private reference indexes are included in this repository.

## License

MIT. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).

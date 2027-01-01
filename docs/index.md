# Smart Farm Wiki — operator handbook

This directory (`docs/`) is the **operator handbook**: architecture, workflows, conventions, validation, and publishing. It is **not** part of the public MkDocs site—[`mkdocs.yml`](../mkdocs.yml) sets `docs_dir: wiki`, so **domain knowledge** is authored under `wiki/` and built to GitHub Pages; read this handbook **in the repository** (or on GitHub’s file browser).

| You want… | Open |
|-----------|------|
| **Farm / ops / DR / research** (published wiki) | [`wiki/index.md`](../wiki/index.md) or [`Reader entry points`](../wiki/topics/reader-entry-points-smart-farm-wiki.md) |
| **How to ingest, validate, and publish** (this handbook) | Sections below |

**Start here**

- [Quickstart](quickstart.md) — template → clone → Obsidian → local docs → GitHub Pages
- [Architecture](architecture.md) — raw vs wiki vs docs layers
- [Agent maintenance](operations/agent-maintenance.md) — how `AGENTS.md` governs automation

**Staged agent prompts** (Smart Farm Wiki): copy-paste pre-prompt and phases from [`wiki/analyses/agentic-wiki-improvement-prompts-strategic-audit.md`](../wiki/analyses/agentic-wiki-improvement-prompts-strategic-audit.md) in the repository (MkDocs publishes `wiki/` only; open that path in the clone).

**Environment**

Dependencies are declared in `pyproject.toml` and locked in `uv.lock`. Run **`uv sync`** once per clone (or after lock changes), then invoke scripts with **`uv run`** (see [Quickstart](quickstart.md)).

**Scripts**

| Script | Purpose |
|--------|---------|
| `scripts/bootstrap.py` | Create missing directories; optional `site_name` |
| `scripts/validate_wiki.py` | Integrity checks (`--strict` in CI) |
| `scripts/rebuild_index.py` | Audit `wiki/index.md` against files on disk |
| `scripts/append_log.py` | Append a formatted `wiki/log.md` entry |
| `scripts/scaffold_page.py` | New page from `templates/` |

The canonical behavioral contract for agents is [`AGENTS.md`](https://github.com/sempervent/llm-wiki-template/blob/main/AGENTS.md) in the repository root (open the same path in your local clone).

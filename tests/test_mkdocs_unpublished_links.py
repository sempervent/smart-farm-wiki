"""Public MkDocs rewrite of unpublished repository links."""

from pathlib import Path
from types import SimpleNamespace

from mkdocs_neutralize_raw_links import on_page_markdown, rewrite_unpublished_repo_links


def _layout(tmp_path: Path) -> tuple[Path, Path, Path]:
    repo = tmp_path / "repo"
    wiki = repo / "wiki"
    (wiki / "topics").mkdir(parents=True)
    (repo / "docs" / "operations").mkdir(parents=True)
    (repo / "scripts").mkdir()
    (repo / "raw" / "processed").mkdir(parents=True)
    (wiki / "index.md").write_text("# home\n", encoding="utf-8")
    (wiki / "log.md").write_text("# log\n", encoding="utf-8")
    (wiki / "topics" / "start.md").write_text("# start\n", encoding="utf-8")
    (repo / "AGENTS.md").write_text("# agents\n", encoding="utf-8")
    (repo / "README.md").write_text("# readme\n", encoding="utf-8")
    (repo / ".gitignore").write_text("raw/**\n", encoding="utf-8")
    (repo / "docs" / "index.md").write_text("# handbook\n", encoding="utf-8")
    (repo / "docs" / "operations" / "publishing.md").write_text("# pub\n", encoding="utf-8")
    (repo / "scripts" / "validate_wiki.py").write_text("# script\n", encoding="utf-8")
    (repo / "raw" / "processed" / "note.md").write_text("# raw\n", encoding="utf-8")
    return repo, wiki, wiki / "index.md"


def test_homepage_agents_link_becomes_github_blob(tmp_path: Path) -> None:
    repo, wiki, page = _layout(tmp_path)
    md = "See [`AGENTS.md`](../AGENTS.md)."
    out = rewrite_unpublished_repo_links(
        md,
        page_src=page,
        repo_root=repo,
        docs_dir=wiki,
        repo_url="https://github.com/sempervent/smart-farm-wiki",
    )
    assert "https://github.com/sempervent/smart-farm-wiki/blob/main/AGENTS.md" in out
    assert "../AGENTS.md" not in out


def test_nested_page_and_log_overshoot_paths(tmp_path: Path) -> None:
    repo, wiki, _page = _layout(tmp_path)
    nested = rewrite_unpublished_repo_links(
        "[handbook](../../docs/index.md) [agents](../../AGENTS.md)",
        page_src=wiki / "topics" / "start.md",
        repo_root=repo,
        docs_dir=wiki,
        repo_url="https://github.com/sempervent/smart-farm-wiki",
    )
    assert "blob/main/docs/index.md" in nested
    assert "blob/main/AGENTS.md" in nested

    log = rewrite_unpublished_repo_links(
        "[readme](../../README.md) [ignore](../../.gitignore) [ok](../README.md)",
        page_src=wiki / "log.md",
        repo_root=repo,
        docs_dir=wiki,
        repo_url="https://github.com/sempervent/smart-farm-wiki",
    )
    assert log.count("blob/main/README.md") == 2
    assert "blob/main/.gitignore" in log
    assert "../../README.md" not in log


def test_wiki_internal_and_raw_links_are_preserved_or_neutralized(tmp_path: Path) -> None:
    repo, wiki, page = _layout(tmp_path)
    (wiki / "overview.md").write_text("# overview\n", encoding="utf-8")
    rewritten = rewrite_unpublished_repo_links(
        "[overview](overview.md) [raw](../raw/processed/note.md)",
        page_src=page,
        repo_root=repo,
        docs_dir=wiki,
        repo_url="https://github.com/sempervent/smart-farm-wiki",
    )
    assert "[overview](overview.md)" in rewritten
    # raw rewrite is the neutralize pass, not the GitHub rewrite
    assert "github.com" not in rewritten

    config = {
        "docs_dir": str(wiki),
        "repo_url": "https://github.com/sempervent/smart-farm-wiki",
        "config_file_path": str(repo / "mkdocs.yml"),
    }
    page_obj = SimpleNamespace(file=SimpleNamespace(src_path="index.md", abs_src_path=str(page)))
    html_md = on_page_markdown(
        "[overview](overview.md) [raw](../raw/processed/note.md) [agents](../AGENTS.md)",
        page=page_obj,
        config=config,
        files=None,
    )
    assert "[overview](overview.md)" in html_md
    assert 'class="raw-source-ref"' in html_md
    assert "blob/main/AGENTS.md" in html_md
    assert "[raw](../raw/processed/note.md)" not in html_md


def test_fragment_is_kept(tmp_path: Path) -> None:
    repo, wiki, page = _layout(tmp_path)
    out = rewrite_unpublished_repo_links(
        "[agents](../AGENTS.md#mission)",
        page_src=page,
        repo_root=repo,
        docs_dir=wiki,
        repo_url="https://github.com/sempervent/smart-farm-wiki",
    )
    assert out.endswith("AGENTS.md#mission)")

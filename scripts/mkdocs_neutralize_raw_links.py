"""
MkDocs hook module: rewrite public HTML links that would 404 on GitHub Pages.

The published site (``docs_dir: wiki``) does not include ``raw/`` or repository
files outside ``wiki/``. Relative markdown links to those paths would otherwise
become broken navigable URLs (including parent-host leaks such as ``../AGENTS.md``
from the wiki home). This hook:

- replaces ``raw/`` links with a non-link span (evidence is not shipped);
- rewrites other unpublished in-repo files to GitHub blob/tree URLs.

Obsidian-authored markdown on disk is unchanged. Register in ``mkdocs.yml``::

    hooks:
      - scripts/mkdocs_neutralize_raw_links.py
"""

from __future__ import annotations

import html
import re
from pathlib import Path
from urllib.parse import quote, unquote

# Standard markdown links (not images)
MD_LINK = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")
# Images pointing at raw/ — drop the image, keep alt as text
MD_IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")

DEFAULT_REPO_URL = "https://github.com/sempervent/smart-farm-wiki"
DEFAULT_REF = "main"
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "javascript:")


def _target_is_raw_path(target: str) -> bool:
    t = target.split("#", 1)[0].split("?", 1)[0].strip()
    return "raw/" in t.replace("\\", "/")


def _span(label: str, target: str) -> str:
    safe_label = html.escape(label, quote=False)
    safe_target = html.escape(target, quote=True)
    return (
        '<span class="raw-source-ref" data-raw-path="true" '
        f'title="Evidence path (not published on this site): {safe_target}">{safe_label}</span>'
    )


def _split_target(target: str) -> tuple[str, str]:
    raw = target.strip()
    if raw.startswith("<") and raw.endswith(">"):
        raw = raw[1:-1].strip()
    fragment = ""
    path = raw
    for sep in ("#", "?"):
        if sep in path:
            path, rest = path.split(sep, 1)
            fragment = sep + rest
            break
    return unquote(path.strip()), fragment


def _repo_root(config) -> Path:
    config_file = getattr(config, "config_file_path", None) or (
        config.get("config_file_path") if hasattr(config, "get") else None
    )
    if config_file:
        return Path(config_file).resolve().parent
    docs_dir = Path(config["docs_dir"]).resolve()
    return docs_dir.parent


def _repo_url(config) -> str:
    url = ""
    if hasattr(config, "get"):
        url = str(config.get("repo_url") or "")
    return url.rstrip("/") or DEFAULT_REPO_URL


def _github_url(repo_url: str, repo_rel: str, *, is_dir: bool, fragment: str) -> str:
    kind = "tree" if is_dir else "blob"
    encoded = "/".join(quote(part, safe="") for part in Path(repo_rel).parts if part not in (".",))
    base = f"{repo_url}/{kind}/{DEFAULT_REF}"
    if encoded:
        base = f"{base}/{encoded}"
    return f"{base}{fragment}"


def _under(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def _repo_rel_for_unpublished_target(
    *,
    page_src: Path,
    path_part: str,
    repo_root: Path,
    docs_dir: Path,
) -> tuple[str, bool] | None:
    """Return (repo-relative path, is_dir) for unpublished in-repo targets."""
    if not path_part or path_part.startswith(EXTERNAL_PREFIXES) or path_part.startswith("#"):
        return None
    if path_part.startswith("/"):
        return None

    resolved = (page_src.parent / path_part).resolve()
    if _under(resolved, docs_dir):
        return None
    if _under(resolved, repo_root / "raw"):
        return None
    if _under(resolved, repo_root):
        rel = resolved.relative_to(repo_root.resolve())
        if not rel.parts or rel.parts[0] == "wiki":
            return None
        return rel.as_posix(), resolved.is_dir()

    # wiki/log.md historically used nested-page ``../../`` prefixes, which escape
    # the repository. If the remainder names a real repo path, still publish it.
    remainder = path_part.replace("\\", "/")
    while remainder.startswith("./"):
        remainder = remainder[2:]
    while remainder.startswith("../"):
        remainder = remainder[3:]
    remainder = remainder.lstrip("/")
    if not remainder or remainder.startswith("raw/") or remainder.split("/", 1)[0] == "wiki":
        return None
    candidate = (repo_root / remainder).resolve()
    if not _under(candidate, repo_root):
        return None
    if _under(candidate, docs_dir) or _under(candidate, repo_root / "raw"):
        return None
    if candidate.exists():
        return candidate.relative_to(repo_root.resolve()).as_posix(), candidate.is_dir()
    return None


def rewrite_unpublished_repo_links(
    markdown: str,
    *,
    page_src: Path,
    repo_root: Path,
    docs_dir: Path,
    repo_url: str,
) -> str:
    def sub_link(m: re.Match[str]) -> str:
        label, target = m.group(1), m.group(2).strip()
        path_part, fragment = _split_target(target)
        mapped = _repo_rel_for_unpublished_target(
            page_src=page_src,
            path_part=path_part,
            repo_root=repo_root,
            docs_dir=docs_dir,
        )
        if mapped is None:
            return m.group(0)
        repo_rel, is_dir = mapped
        url = _github_url(repo_url, repo_rel, is_dir=is_dir, fragment=fragment)
        return f"[{label}]({url})"

    return MD_LINK.sub(sub_link, markdown)


def on_page_markdown(markdown: str, *, page, config, files):
    def sub_link(m: re.Match[str]) -> str:
        label, target = m.group(1), m.group(2).strip()
        if _target_is_raw_path(target):
            return _span(label, target)
        return m.group(0)

    def sub_img(m: re.Match[str]) -> str:
        alt, target = m.group(1), m.group(2).strip()
        if _target_is_raw_path(target):
            return _span(alt or "(image)", target)
        return m.group(0)

    out = MD_LINK.sub(sub_link, markdown)
    out = MD_IMAGE.sub(sub_img, out)

    docs_dir = Path(config["docs_dir"]).resolve()
    repo_root = _repo_root(config)
    src_path = getattr(page.file, "abs_src_path", None)
    if src_path:
        page_src = Path(src_path)
    else:
        page_src = docs_dir / page.file.src_path
    return rewrite_unpublished_repo_links(
        out,
        page_src=page_src,
        repo_root=repo_root,
        docs_dir=docs_dir,
        repo_url=_repo_url(config),
    )

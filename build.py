#!/usr/bin/env python3
"""Build the portfolio from its editable template and publication metadata."""
from datetime import datetime
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"

def resource(url, label):
    return f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a>'

def arxiv_url(paper):
    return paper.get("preprint") or paper["arxiv_submission"]["source"]

def paper_entry(paper, show_summary=False):
    pid = paper["id"]
    authors = ", ".join(
        f"<strong>{escape(name)}</strong>" if name == "Utkarsh Grover" else escape(name)
        for name in paper["authors"])
    date = datetime.fromisoformat(paper["arxiv_submission"]["date"].replace("Z", "+00:00"))
    if paper["category"] == "preprint":
        venue = f"arXiv preprint · {date:%B %Y}"
    else:
        venues = {"listening": "Interspeech 2026", "persa": "BEA 2026", "gdrift": "ICPR 2026",
                  "catrag": "IJCNN 2026", "razor": "CVPR Findings 2026"}
        venue = venues.get(pid, paper["venue"].rstrip("."))
    primary = arxiv_url(paper)
    links = [resource(primary, "arXiv")]
    if paper.get("url") and paper["url"] != primary:
        links.append(resource(paper["url"], "Published version"))
    if paper.get("pdf"):
        links.append(resource(paper["pdf"], "PDF"))
    links.append(f'<button class="ug-cite-toggle" type="button" data-citation="cite-{pid}" '
                 f'aria-controls="cite-{pid}" aria-expanded="false">BibTeX</button>')
    eprint = primary.rsplit("/", 1)[-1]
    citation = (f"@misc{{{pid}{date.year},\n"
                f"  title = {{{paper['title']}}},\n"
                f"  author = {{{' and '.join(paper['authors'])}}},\n"
                f"  year = {{{date.year}}},\n"
                f"  eprint = {{{eprint}}},\n"
                f"  archivePrefix = {{arXiv}},\n"
                f"  url = {{{primary}}}\n" + "}")
    summary = f'<p class="ug-paper-summary">{escape(paper["summary"])}</p>' if show_summary and paper.get("summary") else ""
    return f'''<li class="ug-publication publication" id="paper-{pid}">
  <article aria-labelledby="title-{pid}">
    <h3 id="title-{pid}">{resource(primary, paper["title"])}</h3>
    <p class="ug-authors">{authors}</p>
    <p class="ug-venue">{escape(venue)}</p>
{summary}
    <div class="ug-paper-resources" aria-label="Resources for {escape(paper["short"], quote=True)}">{''.join(links)}</div>
    <div class="ug-citation" id="cite-{pid}" hidden>
      <p class="ug-citation-label">arXiv citation</p>
      <pre><code>{escape(citation)}</code></pre>
    </div>
  </article>
</li>'''

def main():
    papers = json.loads((ROOT / "publications.json").read_text())
    papers.sort(key=lambda p: p["arxiv_submission"]["date"], reverse=True)
    template = (ROOT / "site-template.html").read_text()
    # Ship the markup, styles and controls in one response so cached files
    # from a previous design cannot override the current layout.
    replacements = {
        "{{PORTFOLIO_CSS}}": (DOCS / "styles.css").read_text().rstrip(),
        "{{PORTFOLIO_JS}}": (DOCS / "script.js").read_text().rstrip(),
        "<!-- RECENT_PUBLICATIONS -->": "\n".join(paper_entry(p, True) for p in papers[:4]),
        "<!-- OLDER_PUBLICATIONS -->": "\n".join(paper_entry(p) for p in papers[4:]),
        "{{OLDER_COUNT}}": str(len(papers) - 4),
    }
    for token, value in replacements.items():
        if token not in template:
            raise ValueError(f"Missing template token: {token}")
        template = template.replace(token, value)
    DOCS.mkdir(exist_ok=True)
    (DOCS / "index.html").write_text(template)
    (DOCS / ".nojekyll").touch()
    print(f"Built docs/index.html with {len(papers)} publications.")

if __name__ == "__main__":
    main()

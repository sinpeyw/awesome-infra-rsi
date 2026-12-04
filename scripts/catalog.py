"""Validate and render the bilingual Infra RSI catalog. Python 3.10+, stdlib only."""

from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
import difflib
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "resources.json"
TOKEN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
LANGS = {"zh", "en"}
KINDS = {
    "paper": ("论文方法", "Paper-backed method"), "project": ("项目", "Project"),
    "benchmark": ("评测与集成", "Benchmark / integration"), "study": ("分析研究", "Analysis"),
}
MECHANISMS = {
    "experience": ("经验记忆", "Experience memory"),
    "search-state": ("搜索状态", "Search state"),
    "world-model": ("世界模型", "World model"),
    "retrieval-policy": ("检索策略", "Retrieval policy"),
    "code-evolution": ("代码进化", "Program evolution"),
    "model-update": ("模型更新", "Model updates"),
    "harness-evolution": ("Harness 进化", "Harness evolution"),
    "evaluation": ("闭环评价", "Evaluation"),
}
REUSE = {
    "task": ("任务内", "Within task"),
    "cross-task": ("跨任务", "Across tasks"),
    "cross-session": ("跨会话", "Across sessions"),
    "cross-hardware": ("跨硬件", "Across hardware"),
    "cross-run": ("跨运行", "Across runs"),
    "system-bootstrap": ("反哺 AI 计算栈", "Deployed in the AI compute stack"),
    "evaluation": ("评价与集成", "Evaluation and integration"),
}
LINKS = {
    "paper": ("论文", "Paper"), "publication": ("出版页", "Proceedings"),
    "code": ("代码", "Code"), "project": ("项目", "Project"),
    "blog": ("博客", "Blog"), "docs": ("技术说明", "Write-up"),
    "artifact": ("产物", "Artifacts"),
}
CODE = {
    "public": ("公开仓库", "Public repository"),
    "not-linked": ("未确认官方实现入口", "Official implementation link not confirmed"),
    "artifacts": ("公开项目页或产物；未确认完整实现", "Public project page or artifacts; full implementation not confirmed"),
}
REQUIRED = {
    "id", "name", "title", "kind", "date", "category", "hardware", "mechanisms",
    "reuse", "target", "update", "finding", "limitation", "links", "sources",
    "reviewed_on", "reproduced", "publication", "code_status",
}
OPTIONAL = {
    "arxiv", "version", "authors", "aliases", "related", "date_kind", "date_note",
    "project_evidence", "reproduction_report",
}


def wording(mapping, key, lang):
    return mapping[key][0 if lang == "zh" else 1]


def single(value):
    return isinstance(value, str) and bool(value.strip()) and "\n" not in value and "\r" not in value


def bilingual(value):
    return isinstance(value, dict) and set(value) == LANGS and all(single(v) for v in value.values())


def is_url(value):
    if not single(value) or re.search(r"\s|[<>()]", value):
        return False
    parsed = urlsplit(value)
    return parsed.scheme == "https" and bool(parsed.hostname) and not parsed.username


def string_list(values):
    return isinstance(values, list) and bool(values) and all(single(v) for v in values) and len(values) == len(set(values))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_catalog():
    catalog = json.loads(DATA.read_text(encoding="utf-8"))
    require(isinstance(catalog, dict) and catalog.get("schema_version") == 3, "Expected schema_version=3")
    require(set(catalog) == {"schema_version", "repository_name", "title", "updated", "scope", "categories", "entries"}, "Unknown or missing catalog fields")
    require(catalog["repository_name"] == "awesome-infra-rsi", "Unexpected repository name")
    require(single(catalog["title"]) and bilingual(catalog["scope"]), "Missing title or bilingual scope")
    reviewed = date.fromisoformat(catalog["updated"])
    sections = catalog["categories"]
    require(isinstance(sections, list) and sections, "Expected categories")
    category_ids = []
    for section in sections:
        require(isinstance(section, dict) and set(section) == {"id", "title"}, "Invalid category fields")
        require(single(section["id"]) and TOKEN.fullmatch(section["id"]) and bilingual(section["title"]), "Invalid category")
        category_ids.append(section["id"])
    require(len(category_ids) == len(set(category_ids)), "Duplicate categories")
    items = catalog["entries"]
    require(isinstance(items, list) and items, "Expected entries")
    ids, papers = set(), set()
    for item in items:
        require(isinstance(item, dict) and not (REQUIRED - item.keys()) and not (item.keys() - REQUIRED - OPTIONAL), "Unknown or missing entry fields")
        rid = item["id"]
        require(single(rid) and TOKEN.fullmatch(rid) and rid not in ids, f"Invalid or duplicate ID: {rid}")
        ids.add(rid)
        for field in ("name", "title", "publication", "code_status"):
            require(single(item[field]), f"{rid}: missing {field}")
        require(item["category"] in category_ids and item["kind"] in KINDS, f"{rid}: unknown category or kind")
        require(item["code_status"] in CODE, f"{rid}: unknown code status")
        for field in ("target", "update", "finding", "limitation"):
            require(bilingual(item[field]), f"{rid}: {field} requires Chinese and English annotations")
        for field in ("hardware", "mechanisms", "reuse"):
            require(string_list(item[field]), f"{rid}: invalid {field} list")
        require(set(item["mechanisms"]) <= MECHANISMS.keys() and set(item["reuse"]) <= REUSE.keys(), f"{rid}: unknown mechanism or reuse scope")
        checked = date.fromisoformat(item["reviewed_on"])
        require(checked <= reviewed, f"{rid}: review date is after catalog date")
        published = item["date"]
        if published is not None:
            require(single(published) and re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", published), f"{rid}: date must be YYYY-MM or null")
            require(date.fromisoformat(published + "-01") <= checked, f"{rid}: publication is after review")
        links = item["links"]
        require(isinstance(links, dict) and links and set(links) <= LINKS.keys() and all(is_url(v) for v in links.values()), f"{rid}: invalid source links")
        if item["code_status"] == "public":
            require("code" in links, f"{rid}: public implementation requires a code link")
        sources = item["sources"]
        require(isinstance(sources, list) and sources, f"{rid}: at least one located source is required")
        for source in sources:
            require(isinstance(source, dict) and set(source) == {"url", "locator", "version"}, f"{rid}: invalid source fields")
            require(is_url(source["url"]) and single(source["locator"]) and single(source["version"]), f"{rid}: source requires URL, locator and version")
        require(len({s["url"] for s in sources}) == len(sources), f"{rid}: duplicate evidence source")
        if item["kind"] in {"benchmark", "study"}:
            require(item["category"] == "evaluation" and item["mechanisms"] == ["evaluation"] and item["reuse"] == ["evaluation"], f"{rid}: evaluation and analysis need evaluation labels")
        else:
            require(item["category"] != "evaluation" and "evaluation" not in item["mechanisms"] + item["reuse"], f"{rid}: method needs an improvement mechanism")
        if "arxiv" in item:
            aid = item["arxiv"]
            require(single(aid) and re.fullmatch(r"\d{4}\.\d{4,5}", aid) and aid not in papers, f"{rid}: invalid or duplicate arXiv ID")
            papers.add(aid)
            require(single(item.get("version")) and re.fullmatch(r"v[1-9]\d*", item["version"]), f"{rid}: pin the reviewed paper version")
            require(links.get("paper") == f"https://arxiv.org/abs/{aid}{item['version']}", f"{rid}: paper link must match the reviewed version")
            require(published is not None and string_list(item.get("authors")), f"{rid}: paper needs publication month and authors")
        else:
            require(not ({"version", "authors"} & item.keys()), f"{rid}: paper metadata without an arXiv ID")
        require(item["kind"] not in {"paper", "study"} or "arxiv" in item, f"{rid}: paper or study requires bibliographic metadata")
        if item["kind"] == "project":
            evidence = item.get("project_evidence")
            require(isinstance(evidence, dict) and set(evidence) in ({"blog", "visibility", "source"}, {"writeup", "visibility", "source"}), f"{rid}: project needs a technical write-up and visibility evidence")
            evidence_key = "blog" if "blog" in evidence else "writeup"
            link_key = "blog" if evidence_key == "blog" else "docs"
            require(evidence[evidence_key] == links.get(link_key) and "code" in links, f"{rid}: project needs public code and a linked technical write-up")
            evidence_urls = set(links.values()) | {s["url"] for s in sources}
            require(bilingual(evidence["visibility"]) and is_url(evidence["source"]) and evidence["source"] in evidence_urls, f"{rid}: invalid project visibility evidence")
        else:
            require("project_evidence" not in item, f"{rid}: unexpected project-only evidence")
        require(item.get("date_kind", "paper") in {"paper", "blog", "release"}, f"{rid}: unknown date kind")
        for field in ("aliases", "related"):
            if field in item:
                require(string_list(item[field]), f"{rid}: invalid {field}")
        if "date_note" in item:
            require(single(item["date_note"]), f"{rid}: invalid date note")
        require(type(item["reproduced"]) is bool, f"{rid}: reproduced must be boolean")
        if item["reproduced"]:
            report = item.get("reproduction_report", "")
            report_path = (ROOT / report).resolve()
            require(single(report) and report_path.is_relative_to(ROOT) and report_path.is_file(), f"{rid}: reproduction needs a local report")
        else:
            require("reproduction_report" not in item, f"{rid}: report supplied without reproduction status")
    require(set(category_ids) == {e["category"] for e in items}, "Empty category")
    for item in items:
        require(all(r in ids and r != item["id"] for r in item.get("related", [])), f"{item['id']}: invalid related-work link")
    return catalog


def safe(value):
    return str(value).replace("|", r"\|").replace("\n", " ")


def labels(mapping, values, lang):
    return " / ".join(wording(mapping, value, lang) for value in values)


def links_for(item, lang):
    return " · ".join(f"[{wording(LINKS, key, lang)}]({url})" for key, url in item["links"].items())


def ordered(catalog, category):
    return sorted((e for e in catalog["entries"] if e["category"] == category),
                  key=lambda e: (-(int(e["date"].replace("-", "")) if e["date"] else 0), e["id"]))


def stats(catalog, lang):
    counts = Counter(e["kind"] for e in catalog["entries"])
    evaluation = counts["benchmark"] + counts["study"]
    if lang == "zh":
        return (f"**{counts['paper']} 项论文方法 · {counts['project']} 个项目 · {evaluation} 项评测与分析**"
                f" · 更新于 {catalog['updated']}")
    return (f"**{counts['paper']} paper-backed methods · {counts['project']} projects · {evaluation} evaluation / analysis works**"
            f" · Updated {catalog['updated']}")


SHORT_MECHANISMS = {
    "experience": ("经验记忆", "Memory"),
    "search-state": ("搜索状态", "Search"),
    "world-model": ("世界模型", "World model"),
    "retrieval-policy": ("检索策略", "Retrieval"),
    "code-evolution": ("代码进化", "Code evolution"),
    "model-update": ("模型更新", "Model updates"),
    "harness-evolution": ("Harness 进化", "Harness evolution"),
    "evaluation": ("闭环评价", "Evaluation"),
}
SHORT_REUSE = {
    "task": ("任务内", "Within task"),
    "cross-task": ("跨任务", "Cross-task"),
    "cross-session": ("跨会话", "Cross-session"),
    "cross-hardware": ("跨硬件", "Cross-hardware"),
    "cross-run": ("跨运行", "Cross-run"),
    "system-bootstrap": ("计算栈应用", "AI compute stack"),
    "evaluation": ("评价与集成", "Evaluation / integration"),
}


def resource_entry(item, lang):
    detail = "docs/catalog.md" if lang == "zh" else "docs/catalog.en.md"
    title = item["title"]
    # Expose common method names when the original title does not contain one.
    short_name = item["name"].partition(" · ")[0]
    if short_name.casefold() not in title.casefold():
        title = item["name"] + " — " + title
    if item["kind"] == "project":
        publication = ("技术项目" if lang == "zh" else "Project")
        if item["date"]:
            date_label = ("博客 " if lang == "zh" else "Blog ") if item.get("date_kind") == "blog" else ""
            publication += " · " + date_label + item["date"]
    else:
        publication = item["publication"] + " · " + item["date"]
    links = [f'[[{wording(LINKS, key, lang)}]({item["links"][key]})]'
             for key in ("paper", "code", "blog", "docs", "project", "artifact") if key in item["links"]]
    links.append(f'[[{"详注" if lang == "zh" else "Notes"}]({detail}#{item["id"]})]')
    tags = [wording(SHORT_MECHANISMS, key, lang) for key in item["mechanisms"]]
    if item["kind"] not in {"benchmark", "study"}:
        tags += [wording(SHORT_REUSE, key, lang) for key in item["reuse"]]
    tag_text = " ".join("`" + t + "`" for t in tags)
    punctuation = "" if title.endswith((".", "?", "!")) else "."
    return [
        f'- **{title}**{punctuation} *{publication}*. ' + " ".join(links) + "<br>",
        f'  {tag_text} — {item["update"][lang]}', "",
    ]


def resource_list(catalog, lang):
    zh = lang == "zh"
    lines = [
        '<a id="papers"></a>', "## " + ("论文" if zh else "Papers"), "",
        ("同一分组内按首次提交月份从新到旧排列；链接固定到审阅版本。"
         if zh else "Newest first within each group, using first-submission month. Paper links pin the reviewed version."), "",
    ]
    for category in catalog["categories"]:
        items = [e for e in ordered(catalog, category["id"]) if e["kind"] == "paper"]
        if not items:
            continue
        lines += [f'<a id="{category["id"]}"></a>', f'### {category["title"][lang]}', ""]
        for item in items:
            lines += resource_entry(item, lang)
    lines += ['<a id="projects"></a>', "## " + ("项目" if zh else "Projects"), "",
              ("提供公开实现与技术说明的算子、推理或训练基础设施优化项目。"
               if zh else "Public systems with technical write-ups and concrete kernel, inference or training-infrastructure optimization workflows."), ""]
    projects = sorted((e for e in catalog["entries"] if e["kind"] == "project"),
                      key=lambda e: (-(int(e["date"].replace("-", "")) if e["date"] else 0), e["id"]))
    for item in projects:
        lines += resource_entry(item, lang)
    lines += ['<a id="evaluation"></a>', "## " + ("评测与分析" if zh else "Evaluation and Analysis"), "",
              ("直接研究 Infra 自改进的评价、诊断与生成—验证—部署环境。"
               if zh else "Evaluation, diagnostic studies and generation–validation–deployment environments for self-improving infrastructure."), ""]
    for item in ordered(catalog, "evaluation"):
        lines += resource_entry(item, lang)
    return "\n".join(lines).rstrip()


def details(catalog, lang):
    zh = lang == "zh"
    home = "../README.zh-CN.md" if zh else "../README.md"
    other = "catalog.en.md" if zh else "catalog.md"
    lines = [
        "# Awesome Infra RSI · " + ("资源详录" if zh else "Annotated catalog"), "",
        ("> 由 data/resources.json 生成。修改数据后运行 python scripts/catalog.py build。" if zh else
         "> Generated from data/resources.json. After editing metadata, run python scripts/catalog.py build."), "",
        f"[{'首页' if zh else 'Home'}]({home}) · [{'English' if zh else '中文'}]({other}) · [BibTeX](../references.bib)", "",
        stats(catalog, lang), "",
        (f"性能结论来自作者报告；本仓库独立复现 {sum(e['reproduced'] for e in catalog['entries'])} 项。" if zh else
         f"Performance claims are author-reported; {sum(e['reproduced'] for e in catalog['entries'])} entries independently reproduced by this catalog."), "",
        ("每条记录实际更新的状态、复用范围、发现和限制。一手来源后附章节定位及审阅版本；这不代表全文审稿、代码审计或独立复现。"
         if zh else "Each entry identifies updated state, reuse scope, findings and limits. Primary sources include section locators and reviewed versions; this is not a full peer review, code audit or independent reproduction."), "",
        " · ".join(f'[{c["title"][lang]}](#{c["id"]})' for c in catalog["categories"]), "",
    ]
    by_id = {e["id"]: e for e in catalog["entries"]}
    for category in catalog["categories"]:
        lines += [f'<a id="{category["id"]}"></a>', f'## {category["title"][lang]}', ""]
        for item in ordered(catalog, category["id"]):
            version = f" · arXiv {item['version']}" if item.get("arxiv") else ""
            lines += [
                f'<a id="{item["id"]}"></a>', f'### {item["name"]}', "",
                f'**{item["title"]}**', "",
                f'{item["date"] or "—"} · {wording(KINDS, item["kind"], lang)} · {item["publication"]}{version}',
                f'{labels(MECHANISMS, item["mechanisms"], lang)} · {labels(REUSE, item["reuse"], lang)}', "",
            ]
            fields = [
                ("Infra 对象" if zh else "Infra target", item["target"][lang]),
                ("反馈与更新" if zh else "Feedback and update", item["update"][lang]),
                ("证据与发现" if zh else "Evidence and findings", item["finding"][lang]),
                ("适用边界" if zh else "Limitations", item["limitation"][lang]),
                ("涉及平台" if zh else "Platforms in scope", ", ".join(item["hardware"])),
                ("实现入口" if zh else "Implementation availability", wording(CODE, item["code_status"], lang)),
            ]
            lines += [f"- **{key}**: {value}" for key, value in fields]
            if item.get("aliases"):
                lines.append(f'- **{"别名 / 旧名" if zh else "Aliases / former names"}**: {", ".join(item["aliases"])}')
            if item.get("related"):
                refs = " · ".join(f'[{by_id[r]["name"]}](#{r})' for r in item["related"])
                lines.append(f'- **{"相关工作" if zh else "Related work"}**: {refs}')
            if item["kind"] == "project":
                proof = item["project_evidence"]
                lines.append(f'- **{"行业或社区可见度" if zh else "Industry or community visibility"}**: {proof["visibility"][lang]} [{"依据" if zh else "Source"}]({proof["source"]})')
            if item.get("date_kind") == "blog":
                lines.append("- " + ("月份为所列技术博客的日期，项目首次发布日未据此推断。" if zh else "The month refers to the linked technical blog, not an inferred first project release."))
            if item.get("date_note"):
                lines.append(f'- **{"日期备注" if zh else "Date note"}**: {item["date_note"]}')
            lines += ["", links_for(item, lang), "", ("**来源定位**" if zh else "**Source locations**"), ""]
            for source in item["sources"]:
                lines.append(f'- [{safe(source["version"])}]({source["url"]}) — {source["locator"]}')
            status = ("独立复现" if zh else "Independently reproduced") if item["reproduced"] else ("来源审阅" if zh else "Sources reviewed")
            lines += ["", f'{status}: {item["reviewed_on"]}.']
            if item["reproduced"]:
                lines.append(f'[{"复现报告" if zh else "Reproduction report"}](../{item["reproduction_report"]})')
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def bib_escape(value):
    return value.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_")


def bibliography(catalog):
    lines = ["% Generated by scripts/catalog.py from data/resources.json.",
             "% Cite the original works. This file covers paper-backed entries only.", ""]
    for item in sorted((e for e in catalog["entries"] if e.get("arxiv")), key=lambda e: e["id"]):
        authors = ["{" + a + "}" if a.endswith(" Team") else a for a in item["authors"]]
        note = f"arXiv {item['version']}"
        if item["publication"] != "arXiv":
            note += "; " + item["publication"]
        fields = {
            "title": "{" + bib_escape(item["title"]) + "}",
            "author": bib_escape(" and ".join(authors)),
            "year": item["date"][:4],
            "eprint": item["arxiv"],
            "archivePrefix": "arXiv",
            "doi": "10.48550/arXiv." + item["arxiv"],
            "url": item["links"]["paper"],
            "note": note,
        }
        lines += [f"@misc{{{item['id']},"]
        lines += [f"  {key} = {{{value}}}," for key, value in fields.items()]
        lines += ["}", ""]
    return "\n".join(lines)


def replace_block(text, name, content):
    begin, end = f"<!-- BEGIN {name} -->", f"<!-- END {name} -->"
    require(text.count(begin) == 1 and text.count(end) == 1, f"README requires one {name} marker pair")
    left, rest = text.split(begin, 1)
    _, right = rest.split(end, 1)
    return f"{left}{begin}\n{content}\n{end}{right}"


def outputs(catalog):
    result = {}
    for lang, filename in (("en", "README.md"), ("zh", "README.zh-CN.md")):
        text = (ROOT / filename).read_text(encoding="utf-8")
        text = replace_block(text, "STATS", stats(catalog, lang))
        result[ROOT / filename] = replace_block(text, "CATALOG", resource_list(catalog, lang))
        result[ROOT / "docs" / ("catalog.md" if lang == "zh" else "catalog.en.md")] = details(catalog, lang)
    result[ROOT / "references.bib"] = bibliography(catalog)
    return result


def without_fences(text):
    return re.sub(r"(?ms)^([~]{3,}|[`]{3,}).*?^\1\s*$", "", text)


def markdown_anchors(text):
    anchors = set(re.findall(r'<a\s+(?:id|name)="([^"]+)"', text))
    used = Counter()
    for heading in re.findall(r"(?m)^#{1,6}\s+(.+?)\s*#*\s*$", without_fences(text)):
        heading = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", heading)
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        suffix = used[slug]
        used[slug] += 1
        anchors.add(slug + (f"-{suffix}" if suffix else ""))
    return anchors


def markdown_files():
    excluded = {".git", ".cache", ".venv", "node_modules", "__pycache__"}
    return [p for p in ROOT.rglob("*.md") if not excluded.intersection(p.relative_to(ROOT).parts)]


class HTMLLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src"):
            if attrs.get(key):
                self.targets.append(attrs[key])
        if tag == "source" and attrs.get("srcset"):
            self.targets.extend(part.strip().split()[0] for part in attrs["srcset"].split(",") if part.strip())


def local_link_errors():
    errors = []
    for path in markdown_files():
        body = without_fences(path.read_text(encoding="utf-8"))
        html = HTMLLinks()
        html.feed(body)
        targets = re.findall(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", body)
        for raw in targets + html.targets:
            target = urlsplit(raw.strip("<>"))
            if target.scheme or target.netloc:
                continue
            destination = (path.parent / unquote(target.path)).resolve() if target.path else path
            if not destination.is_relative_to(ROOT) or not destination.is_file():
                errors.append(f"{path.relative_to(ROOT)}: missing local link {raw}")
            elif target.fragment and destination.suffix == ".md":
                if unquote(target.fragment) not in markdown_anchors(destination.read_text(encoding="utf-8")):
                    errors.append(f"{path.relative_to(ROOT)}: missing anchor {raw}")
    return errors


def external_links(catalog, timeout, workers, report):
    urls = sorted({url for e in catalog["entries"] for url in list(e["links"].values()) + [s["url"] for s in e["sources"]]})
    def probe(url):
        request = Request(url, headers={"User-Agent": "awesome-infra-rsi-link-check/1.0"})
        try:
            with urlopen(request, timeout=timeout) as response:
                return {"url": url, "status": response.status, "result": "reachable", "final_url": response.url}
        except HTTPError as error:
            return {"url": url, "status": error.code, "result": "broken" if error.code in {404, 410} else "unverified"}
        except (URLError, TimeoutError, OSError, ValueError) as error:
            return {"url": url, "status": None, "result": "unverified", "error": str(error)}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(probe, urls))
    counts = Counter(r["result"] for r in results)
    payload = {"checked_at": datetime.now(timezone.utc).isoformat(), "counts": dict(counts), "links": results}
    if report:
        path = Path(report)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"External URLs: {len(results)}; reachable={counts['reachable']}; broken={counts['broken']}; unverified={counts['unverified']}")
    for row in results:
        if row["result"] != "reachable":
            print(f"{row['result']}: {row['url']} ({row.get('status') or row.get('error')})")
    return 1 if counts["broken"] else (2 if counts["unverified"] else 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("build", "check", "validate", "links"))
    parser.add_argument("--timeout", type=float, default=10, help="Per-request timeout for links (seconds)")
    parser.add_argument("--workers", type=int, default=4, help="Concurrent link requests, 1–8")
    parser.add_argument("--report", help="Write a JSON link report; unverified URLs are not labelled broken")
    args = parser.parse_args()
    try:
        catalog = read_catalog()
        if args.command == "validate":
            print(f"Valid metadata: {len(catalog['entries'])} entries.")
            return 0
        if args.command == "links":
            require(1 <= args.workers <= 8 and args.timeout > 0, "Use 1–8 workers and a positive timeout")
            return external_links(catalog, args.timeout, args.workers, args.report)
        expected = outputs(catalog)
        for path, content in expected.items():
            if args.command == "build":
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("w", encoding="utf-8", newline="\n") as stream:
                    stream.write(content)
                print(f"Generated {path.relative_to(ROOT)}")
            else:
                current = path.read_text(encoding="utf-8") if path.exists() else ""
                if current != content:
                    print(f"Outdated generated content: {path.relative_to(ROOT)}", file=sys.stderr)
                    print("\n".join(list(difflib.unified_diff(current.splitlines(), content.splitlines(), n=1))[:20]), file=sys.stderr)
                    print("Run: python scripts/catalog.py build", file=sys.stderr)
                    return 1
        errors = local_link_errors()
        require(not errors, "\n".join(errors))
        print(f"OK: {len(catalog['entries'])} entries; metadata, bilingual generated files, bibliography and local links.")
        print("External URLs and performance claims are not tested by this command.")
        return 0
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"Catalog error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

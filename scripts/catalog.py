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
    "paper": ("论文", "Paper"), "project": ("项目", "Project"),
    "benchmark": ("评测基准", "Benchmark"), "study": ("分析研究", "Analysis"),
}
MECHANISMS = {
    "memory": ("经验记忆", "Memory"),
    "search": ("搜索进化", "Search & Evolution"),
    "model-guidance": ("模型引导", "Model Guidance"),
    "harness": ("Harness 进化", "Harness Evolution"),
    "parameter-learning": ("参数学习", "Parameter Learning"),
    "evaluation": ("评测反馈", "Evaluation Feedback"),
}
MECHANISM_NOTES = {
    "memory": (
        "保留并检索执行经验、已验证实现或优化知识，指导后续决策。",
        "Retain and retrieve execution experience, verified implementations or optimization knowledge to guide later decisions.",
    ),
    "search": (
        "依据实测结果选择和演化候选程序，保留实现谱系或搜索树。",
        "Use measured feedback to select and evolve candidate programs, retaining implementation lineage or search trees.",
    ),
    "model-guidance": (
        "用执行结果校准性能、内存或行动预测，指导后续搜索。",
        "Calibrate predictions of performance, memory or action outcomes using execution results to guide further search.",
    ),
    "harness": (
        "依据反馈调整提示词、工具、验证规则或代理协作流程。",
        "Adapt prompts, tools, verification rules or agent coordination from feedback.",
    ),
    "parameter-learning": (
        "用执行反馈更新负责生成或优化 Infra 的代理参数。",
        "Use execution feedback to update the parameters of agents that generate or optimize infrastructure.",
    ),
    "evaluation": (
        "通过正确性检查、可信计时和独立复验筛选改进。",
        "Select improvements through correctness checks, reliable timing and independent verification.",
    ),
}
ROLES = {
    "method": ("优化方法", "Optimization Method"),
    "optimizer-training": ("优化代理训练", "Optimizer Training"),
    "platform": ("支撑平台", "Platform"),
    "evaluation": ("评测与分析", "Evaluation / Analysis"),
}
RSI_RELATIONS = {
    "optimizer-learning": ("优化器学习", "Optimizer Learning"),
    "process-evolution": ("改进流程演化", "Improvement-Process Evolution"),
    "compute-feedback": ("计算栈反哺", "Compute Feedback"),
    "loop-component": ("关键环节", "Loop Component"),
    "platform": ("闭环支撑", "Loop Infrastructure"),
    "evaluation": ("闭环评测", "Loop Evaluation"),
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
CODE_STATUSES = {"public", "not-linked", "artifacts"}
REQUIRED = {
    "id", "name", "title", "kind", "date", "category", "role", "hardware", "mechanisms",
    "reuse", "target", "state", "update", "finding", "limitation", "links", "sources",
    "reviewed_on", "reproduced", "publication", "code_status", "institutions", "rsi_relation",
}
OPTIONAL = {
    "arxiv", "version", "authors", "aliases", "related", "date_kind", "date_note",
    "project_evidence", "reproduction_report", "secondary_categories", "category_note", "summary", "venue",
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
    require(isinstance(catalog, dict) and catalog.get("schema_version") == 7, "Expected schema_version=7")
    require(set(catalog) == {"schema_version", "repository_name", "title", "updated", "scope", "categories", "entries"}, "Unknown or missing catalog fields")
    require(catalog["repository_name"] == "awesome-infra-rsi", "Unexpected repository name")
    require(single(catalog["title"]) and bilingual(catalog["scope"]), "Missing title or bilingual scope")
    reviewed = date.fromisoformat(catalog["updated"])
    sections = catalog["categories"]
    require(isinstance(sections, list) and sections, "Expected categories")
    category_ids = []
    for section in sections:
        require(isinstance(section, dict) and set(section) == {"id", "title", "description"}, "Invalid category fields")
        require(single(section["id"]) and TOKEN.fullmatch(section["id"]) and bilingual(section["title"]) and bilingual(section["description"]), "Invalid category")
        category_ids.append(section["id"])
    require(len(category_ids) == len(set(category_ids)), "Duplicate categories")
    require(set(category_ids) == {"kernels", "compilers", "inference", "training", "scheduling"}, "Expected five Infra target categories")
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
        require(string_list(item["institutions"]) and len(item["institutions"]) <= 2,
                f"{rid}: list one or two source-verified institutions or publishing teams")
        require(item["category"] in category_ids and item["kind"] in KINDS, f"{rid}: unknown category or kind")
        require(item["role"] in ROLES, f"{rid}: unknown resource role")
        relation = item["rsi_relation"]
        require(single(relation) and relation in RSI_RELATIONS, f"{rid}: unknown RSI relationship")
        require((item["role"] == "platform") == (relation == "platform"), f"{rid}: platform role and relationship disagree")
        require((item["role"] == "evaluation") == (relation == "evaluation"), f"{rid}: evaluation role and relationship disagree")
        if relation == "compute-feedback":
            require(item["role"] == "method" and "system-bootstrap" in item["reuse"], f"{rid}: compute feedback requires a documented AI-compute return path")
        if "secondary_categories" in item:
            secondary = item["secondary_categories"]
            require(string_list(secondary) and set(secondary) <= set(category_ids) - {item["category"]}, f"{rid}: invalid secondary categories")
            require("category_note" in item, f"{rid}: explain the scope of secondary categories")
        if "category_note" in item:
            require(bilingual(item["category_note"]), f"{rid}: category note requires both languages")
        if "summary" in item:
            require(bilingual(item["summary"]), f"{rid}: summary requires both languages")
        require(item["code_status"] in CODE_STATUSES, f"{rid}: unknown code status")
        for field in ("target", "state", "update", "finding", "limitation"):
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
        if "venue" in item:
            venue = item["venue"]
            require(isinstance(venue, dict) and set(venue) == {"name", "year", "url"}, f"{rid}: invalid venue fields")
            require(single(venue["name"]) and type(venue["year"]) is int and 1900 <= venue["year"] <= checked.year + 1,
                    f"{rid}: venue requires a short name and conference or publication year")
            require(is_url(venue["url"]) and venue["url"] in {s["url"] for s in sources},
                    f"{rid}: venue requires a located acceptance or publication source")
            require(item["publication"] == f'{venue["name"]} {venue["year"]}', f"{rid}: publication and venue disagree")
        elif item.get("arxiv"):
            require(item["publication"] == "arXiv", f"{rid}: a named venue requires verified venue metadata")
        if item["kind"] in {"benchmark", "study"}:
            require(item["role"] == "evaluation" and item["mechanisms"] == ["evaluation"] and item["reuse"] == ["evaluation"], f"{rid}: evaluation and analysis need an evaluation role and labels")
        else:
            require(item["role"] != "evaluation" and set(item["mechanisms"]) - {"evaluation"} and "evaluation" not in item["reuse"], f"{rid}: method needs an improvement mechanism and reuse scope")
        if item["role"] == "optimizer-training":
            require("parameter-learning" in item["mechanisms"], f"{rid}: optimizer training needs parameter learning")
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
            require(single(item["date_note"]) or bilingual(item["date_note"]), f"{rid}: invalid date note")
        require(type(item["reproduced"]) is bool, f"{rid}: reproduced must be boolean")
        if item["reproduced"]:
            report = item.get("reproduction_report", "")
            report_path = (ROOT / report).resolve()
            require(single(report) and report_path.is_relative_to(ROOT) and report_path.is_file(), f"{rid}: reproduction needs a local report")
        else:
            require("reproduction_report" not in item, f"{rid}: report supplied without reproduction status")
    covered = {key for e in items for key in [e["category"], *e.get("secondary_categories", [])]}
    require(set(category_ids) == covered, "Category has no entries or cross-references")
    for item in items:
        require(all(r in ids and r != item["id"] for r in item.get("related", [])), f"{item['id']}: invalid related-work link")
    return catalog


def safe(value):
    return str(value).replace("|", r"\|").replace("\n", " ")


def labels(mapping, values, lang):
    return " / ".join(wording(mapping, value, lang) for value in values)


def links_for(item, lang):
    return " · ".join(f"[{wording(LINKS, key, lang)}]({url})" for key, url in item["links"].items())


def source_link(source, lang):
    version = source["version"]
    snapshot = re.match(r"blob ([a-f0-9]{40})", version)
    if snapshot:
        label = ("仓库快照 " if lang == "zh" else "Snapshot ") + snapshot[1][:10]
    elif "checked " in version:
        if urlsplit(source["url"]).hostname == "github.com":
            label = "仓库文档" if lang == "zh" else "Repository docs"
        else:
            label = "技术文章" if lang == "zh" else "Technical article"
    else:
        label = version
    tooltip = version.replace('"', "&quot;")
    return f'[{safe(label)}]({source["url"]} "{tooltip}")'


def ordered(catalog, category=None):
    return sorted((e for e in catalog["entries"] if category is None or e["category"] == category),
                  key=lambda e: (-(int(e["date"].replace("-", "")) if e["date"] else 0), e["id"]))


def category_names(catalog, item, lang):
    names = {c["id"]: c["title"][lang] for c in catalog["categories"]}
    primary = names[item["category"]]
    if item.get("secondary_categories"):
        secondary = " / ".join(names[key] for key in item["secondary_categories"])
        primary += ("（兼及：" if lang == "zh" else " (also: ") + secondary + ("）" if lang == "zh" else ")")
    return primary


def updated_label(catalog, lang):
    return ("更新于 " if lang == "zh" else "Updated ") + catalog["updated"]


def metadata_line(item, lang, detailed=False):
    parts = [" / ".join(item["institutions"])]
    if "venue" in item:
        venue = item["venue"]
        parts.append(f'[{venue["name"]} ’{venue["year"] % 100:02d}]({venue["url"]})')
    elif item["kind"] == "project":
        parts.append("项目" if lang == "zh" else "Project")
    elif not item.get("arxiv"):
        parts.append(wording(KINDS, item["kind"], lang))
    elif not detailed:
        parts.append(item["publication"])
    if detailed and item.get("arxiv"):
        parts.append("arXiv " + item["version"])
    if item["date"]:
        prefix = ("博客 " if lang == "zh" else "Blog ") if item.get("date_kind") == "blog" else ""
        parts.append(prefix + item["date"])
    return " · ".join(parts)


def resource_entry(item, lang):
    detail = "docs/catalog.md" if lang == "zh" else "docs/catalog.en.md"
    title = item["title"]
    # Expose common method names when the original title does not contain one.
    short_name = item["name"].partition(" · ")[0]
    if short_name.casefold() not in title.casefold():
        title = short_name + " — " + title
    publication = metadata_line(item, lang)
    links = [f'[[{wording(LINKS, key, lang)}]({item["links"][key]})]'
             for key in ("paper", "code", "blog", "docs", "project", "artifact") if key in item["links"]]
    links.append(f'[[{"详注" if lang == "zh" else "Notes"}]({detail}#{item["id"]})]')
    tags = [f'`{wording(MECHANISMS, key, lang)}`' for key in item["mechanisms"]]
    if item["role"] in {"optimizer-training", "platform"}:
        tags.append(f'`{wording(ROLES, item["role"], lang)}`')
    elif item["rsi_relation"] == "loop-component":
        tags.append(f'`{"关键环节" if lang == "zh" else "Component"}`')
    tag_text = " ".join(tags)
    punctuation = "" if title.endswith((".", "?", "!")) else "."
    return [
        f'- **{title}**{punctuation} *{publication}*. ' + " ".join(links) + "<br>",
        f'  {tag_text} — {item.get("summary", item["update"])[lang]}', "",
    ]


def contents(catalog, lang):
    zh = lang == "zh"
    lines = [
        "## " + ("目录" if zh else "Contents"), "",
    ]
    lines += [f'- [{c["title"][lang]}](#{c["id"]})' for c in catalog["categories"]]
    lines += [
        f'- [{"评测基准" if zh else "Benchmarks"}](#evaluation)', "",
        '<a id="memory"></a><a id="learning"></a><a id="evolution"></a>',
    ]
    return "\n".join(lines)


def resource_list(catalog, lang):
    zh = lang == "zh"
    # Keep historical section anchors at the start of the list.
    lines = [
        '<a id="resources"></a><a id="papers"></a><a id="projects"></a>', "",
    ]
    for category in catalog["categories"]:
        items = [e for e in ordered(catalog, category["id"]) if e["role"] != "evaluation"]
        related = [e for e in ordered(catalog) if e["role"] != "evaluation" and category["id"] in e.get("secondary_categories", [])]
        if not items and not related:
            continue
        aliases = '<a id="systems"></a>' if category["id"] == "inference" else ""
        lines += [aliases + f'<a id="{category["id"]}"></a>', "", f'## {category["title"][lang]}', ""]
        for item in items:
            lines += resource_entry(item, lang)
        if related:
            detail = "docs/catalog.md" if zh else "docs/catalog.en.md"
            refs = " · ".join(f'[{e["name"]}]({detail}#{e["id"]})' for e in related)
            lines += [("**相关应用：** " if zh else "**Related applications:** ") + refs, ""]
    lines += ['<a id="evaluation"></a>', "", "## " + ("评测基准" if zh else "Benchmarks"), ""]
    for item in ordered(catalog):
        if item["role"] != "evaluation":
            continue
        lines += resource_entry(item, lang)
    return "\n".join(lines).rstrip()


def mechanism_index(catalog, lang):
    zh = lang == "zh"
    home = "../README.zh-CN.md" if zh else "../README.md"
    detail = "catalog.md" if zh else "catalog.en.md"
    other = "mechanisms.en.md" if zh else "mechanisms.md"
    lines = [
        "# " + ("机制索引" if zh else "Mechanism Index"), "",
        "<!-- Generated by scripts/catalog.py from data/resources.json. -->", "",
        f'[{"首页" if zh else "Home"}]({home}) · [{"详录" if zh else "Catalog"}]({detail}) · [{"English" if zh else "中文"}]({other}) · [{"收录与分类" if zh else "Scope"}](../CONTRIBUTING.md#{"scope-zh" if zh else "scope"})', "",
        ("标签描述机制，收录仍须满足直接关联 RSI 与 Infra 的[规则](../CONTRIBUTING.md#scope-zh)。" if zh else
         "Mechanism labels describe how a work operates. Inclusion follows the [RSI and Infra scope](../CONTRIBUTING.md#scope)."), "",
        " · ".join(f'[{wording(MECHANISMS, key, lang)}](#{key})' for key in MECHANISMS), "",
    ]
    for mechanism in MECHANISMS:
        lines += [f'<a id="{mechanism}"></a>', "", f'## {wording(MECHANISMS, mechanism, lang)}', "", wording(MECHANISM_NOTES, mechanism, lang), ""]
        lines += [("| 工作 | Infra 优化对象 | 资源角色 |" if zh else "| Work | Infra Target | Role |"), "| --- | --- | --- |"]
        for category in catalog["categories"]:
            for item in ordered(catalog, category["id"]):
                if mechanism not in item["mechanisms"]:
                    continue
                lines.append(f'| [{safe(item["name"])}]({detail}#{item["id"]}) | {safe(category_names(catalog, item, lang))} | {wording(ROLES, item["role"], lang)} |')
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def details(catalog, lang):
    zh = lang == "zh"
    home = "../README.zh-CN.md" if zh else "../README.md"
    other = "catalog.en.md" if zh else "catalog.md"
    lines = [
        "# Awesome Infra RSI · " + ("资源详录" if zh else "Annotated catalog"), "",
        "<!-- Generated by scripts/catalog.py from data/resources.json. -->", "",
        f"[{'首页' if zh else 'Home'}]({home}) · [{'English' if zh else '中文'}]({other}) · [BibTeX](../references.bib) · [{'机制索引' if zh else 'Mechanisms'}]({'mechanisms.md' if zh else 'mechanisms.en.md'})", "",
        updated_label(catalog, lang), "",
        (("性能结果来自原作者，本仓库尚未独立复现。" if zh else
          "Performance results are author-reported and have not been independently reproduced here.")
         if not any(e["reproduced"] for e in catalog["entries"]) else
         ("性能结果来自原作者，独立复现记录见各条目。" if zh else
          "Performance results are author-reported. Independent reproductions are linked in the entries.")), "",
        " · ".join(f'[{c["title"][lang]}](#{c["id"]})' for c in catalog["categories"]) + (" · [评测基准](#evaluation)" if zh else " · [Benchmarks](#evaluation)"), "",
    ]
    by_id = {e["id"]: e for e in catalog["entries"]}
    groups = [(c["id"], c["title"][lang], [e for e in ordered(catalog, c["id"]) if e["role"] != "evaluation"]) for c in catalog["categories"]]
    groups.append(("evaluation", "评测基准" if zh else "Benchmarks", [e for e in ordered(catalog) if e["role"] == "evaluation"]))
    for category_id, title, items in groups:
        aliases = ""
        if category_id == "kernels":
            aliases = '<a id="memory"></a><a id="learning"></a><a id="evolution"></a>'
        elif category_id == "inference":
            aliases = '<a id="systems"></a>'
        lines += [aliases + f'<a id="{category_id}"></a>', "", f'## {title}', ""]
        if not items:
            related = [e for e in ordered(catalog) if e["role"] != "evaluation" and category_id in e.get("secondary_categories", [])]
            refs = " · ".join(f'[{e["name"]}](#{e["id"]})' for e in related)
            lines += [("相关应用：" if zh else "Related applications: ") + refs, ""]
        for item in items:
            publication = metadata_line(item, lang, detailed=True)
            if item["kind"] == "study":
                publication += " · " + wording(KINDS, "study", lang)
            tags = [labels(MECHANISMS, item["mechanisms"], lang)]
            if item["role"] != "evaluation":
                tags.append(labels(REUSE, item["reuse"], lang))
            if item["role"] in {"optimizer-training", "platform"}:
                tags.append(wording(ROLES, item["role"], lang))
            lines += [
                f'<a id="{item["id"]}"></a>', "", f'### {item["name"]}', "",
                f'**{item["title"]}**', "",
                publication + " · " + " · ".join(tags), "",
            ]
            fields = [
                ("RSI 关联" if zh else "RSI Relationship", wording(RSI_RELATIONS, item["rsi_relation"], lang)),
                ("对象" if zh else "Target", item["target"][lang]),
                ("机制" if zh else "Mechanism", item["update"][lang]),
                ("证据" if zh else "Evidence", item["finding"][lang]),
                ("限制" if zh else "Limitations", item["limitation"][lang]),
                ("平台" if zh else "Platforms", ", ".join(item["hardware"])),
            ]
            if item["role"] != "evaluation":
                fields.insert(2, ("继承状态" if zh else "Inherited State", item["state"][lang]))
            lines += [f"- **{key}**: {value}" for key, value in fields]
            if item.get("aliases"):
                lines.append(f'- **{"别名" if zh else "Aliases"}**: {", ".join(item["aliases"])}')
            if item.get("related"):
                refs = " · ".join(f'[{by_id[r]["name"]}](#{r})' for r in item["related"])
                lines.append(f'- **{"相关工作" if zh else "Related work"}**: {refs}')
            if item.get("date_note"):
                note = item["date_note"][lang] if isinstance(item["date_note"], dict) else item["date_note"]
                lines.append(f'- **{"日期" if zh else "Date note"}**: {note}')
            lines += ["", links_for(item, lang), "", ("**来源**" if zh else "**Sources**"), ""]
            for source in item["sources"]:
                lines.append(f'- {source_link(source, lang)} — {source["locator"]}')
            if item["reproduced"]:
                lines += ["", f'[{"复现报告" if zh else "Reproduction report"}](../{item["reproduction_report"]}) · {item["reviewed_on"]}']
            elif item["reviewed_on"] != catalog["updated"]:
                lines += ["", f'{"来源核对" if zh else "Sources reviewed"}: {item["reviewed_on"]}.']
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
        if "venue" in item:
            note += " · " + item["venue"]["name"] + " " + str(item["venue"]["year"])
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
        text = replace_block(text, "UPDATED", updated_label(catalog, lang))
        text = replace_block(text, "CONTENTS", contents(catalog, lang))
        result[ROOT / filename] = replace_block(text, "CATALOG", resource_list(catalog, lang))
        result[ROOT / "docs" / ("catalog.md" if lang == "zh" else "catalog.en.md")] = details(catalog, lang)
        result[ROOT / "docs" / ("mechanisms.md" if lang == "zh" else "mechanisms.en.md")] = mechanism_index(catalog, lang)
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
    parser.add_argument("command", choices=("build", "check", "links"))
    parser.add_argument("--timeout", type=float, default=10, help="Per-request timeout for links (seconds)")
    parser.add_argument("--workers", type=int, default=4, help="Concurrent link requests, 1–8")
    parser.add_argument("--report", help="Write a JSON link report; unverified URLs are not labelled broken")
    args = parser.parse_args()
    try:
        catalog = read_catalog()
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

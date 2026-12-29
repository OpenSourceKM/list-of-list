#!/usr/bin/env python3
"""Build all views for list-of-list from the single source of truth: data/entries.csv.

Usage:
    python3 scripts/build.py            # validate and generate README.md, list.md, entries.json, llms.txt
    python3 scripts/build.py --check    # validate and verify generated views are up to date

Cross-repo validation:
    `related` values are checked against glossary/data/terms.csv IDs and
    oskm/ontology/nodes.json IDs when those sibling repositories are present.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "entries.csv"
README = ROOT / "README.md"
LIST_MD = ROOT / "list.md"
ENTRIES_JSON = ROOT / "entries.json"
LLMS_TXT = ROOT / "llms.txt"

REQUIRED_COLUMNS = [
    "id", "category", "zh", "en", "type", "url", "extra_urls",
    "audience", "openness", "activity", "verified", "status", "summary", "related",
]

CATEGORIES = [
    ("guides", "开源指南与课程", "面向个人、企业与教育科研的入门指南、治理手册与课程体系"),
    ("programs", "开源赛事与导师项目", "可报名的开源实习、导师计划与年度贡献活动"),
    ("organizations", "三方开源组织", "具公共治理或标准职能的国际与国内开源基金会、联盟"),
    ("licenses", "开源许可证与选择器", "主流 OSI 认证许可、内容许可与权威清单工具"),
    ("books", "开源图书", "经核验出版信息的开源历史、治理、社区与商业著作"),
    ("media", "开源主题影视与视听节目", "记录开源运动与计算历史的纪录片"),
    ("culture", "开源文化、科普与艺术项目", "人物档案、科普资料与开源艺术项目"),
    ("open-ai", "开放模型与数据集（按 OSAID 分层）", "按 OSI OSAID 1.0 开放程度分层的模型、数据集与元数据规范"),
    ("ai-licenses", "模型与数据许可证对照", "区分开源许可、开放权重与用途限制条款的对照资源"),
    ("ai-governance", "AI 治理与合规框架", "国际与国内监管框架、OSPO 治理蓝图与供应链安全指引"),
    ("ospo-tools", "OSPO 自动化工具与 Agent 实践", "SBOM、许可证扫描、依赖更新与 Agent 访问规范工具"),
]

VALID_TYPE = {
    "guide", "course", "program", "index", "organization", "license", "book",
    "media", "culture", "definition", "model", "dataset", "metadata-spec",
    "framework", "tool",
}
VALID_STATUS = {"verified", "review"}
VALID_ACTIVITY = {"active", "stable", "dormant", "archived"}
ACTIVITY_LABEL = {
    "active": "持续更新",
    "stable": "长期有效",
    "dormant": "低频更新",
    "archived": "已归档",
}
STATUS_LABEL = {"verified": "已核验", "review": "待复核"}
CATEGORY_IDS = [c[0] for c in CATEGORIES]

REMOVED_ENTRIES = [
    ("Gitee 开源指北 Pages 地址", "https://oschina.gitee.io/opensource-guide/", "404 失效，已替换为 Gitee 仓库地址"),
    ("Open Education Consortium", "http://www.oeconsortium.org/", "502 不可达，且与软件开源核心关联较弱"),
    ("OSGeo 旧 about 页面", "http://www.osgeo.org/content/foundation/about.html", "404 失效，已替换为 osgeo.org/about/"),
    ("GNOME 基金会旧地址", "https://www.gnome.org/foundation/", "404 失效，已替换为 foundation.gnome.org"),
    ("开源之书·共读书单", "https://osbook.club/work/", "域名不可达"),
    ("Permissionless Software Foundation", "https://psfoundation.cash/", "域名不可达且概念存在争议"),
    ("OpenUK 科普动画（YouTube）", "https://www.youtube.com/watch?v=CoR-P0zfFzw", "当前网络不可达，且视频内容缺乏可核验文字稿"),
    ("Digital Freedom Foundation / Drupal Association / Open Source Matters / NetBSD Foundation / LPI / OSADL / Software Freedom Law Center", "-", "链接异常或主题偏离核心精选范围，保留在历史提交中可随时恢复"),
    ("《Open Sources: Voices from the Open Source Revolution》", "-", "缺少可核验的权威在线书页，暂不收录"),
    ("《商业开源：开源软件许可实用指南》（Open (Source) for Business）", "-", "缺少可核验的出版社书页，相关域名为待售页，暂不收录"),
    ("各分类中的 TODO 占位与编号跳号", "-", "精选化改造后移除，改由核验状态与待复核机制承接"),
]


def split_semicolon(value: str) -> list[str]:
    return [x.strip() for x in value.split(";") if x.strip()]


def parse_extra_urls(value: str) -> list[dict[str, str]]:
    result = []
    for part in split_semicolon(value):
        if "|" not in part:
            raise ValueError(f"extra_urls 条目格式应为 标签|URL：{part}")
        label, url = part.split("|", 1)
        if not label.strip() or not re.match(r"^https?://", url.strip()):
            raise ValueError(f"extra_urls 非法：{part}")
        result.append({"label": label.strip(), "url": url.strip()})
    return result


def load_cross_repo_ids() -> tuple[set[str], set[str]]:
    glossary_ids: set[str] = set()
    ontology_ids: set[str] = set()
    glossary_csv = ROOT.parent / "glossary" / "data" / "terms.csv"
    ontology_json = ROOT.parent / "oskm" / "ontology" / "nodes.json"
    if glossary_csv.exists():
        with glossary_csv.open(encoding="utf-8-sig", newline="") as f:
            glossary_ids = {r["id"] for r in csv.DictReader(f)}
    if ontology_json.exists():
        data = json.loads(ontology_json.read_text(encoding="utf-8"))
        def walk(node: dict) -> None:
            ontology_ids.add(node["id"])
            for child in node.get("children", []):
                walk(child)
        walk(data["root"])
    return glossary_ids, ontology_ids


def load_entries() -> list[dict[str, str]]:
    with SOURCE.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError(f"CSV 表头不符：期望 {REQUIRED_COLUMNS}，实际 {reader.fieldnames}")
        rows = list(reader)

    errors: list[str] = []
    ids: set[str] = set()
    glossary_ids, ontology_ids = load_cross_repo_ids()

    for i, row in enumerate(rows, start=2):
        for col in REQUIRED_COLUMNS:
            if row.get(col) is None:
                errors.append(f"第 {i} 行缺少列 {col}")
        if row.get("id") is None:
            continue
        for col in ["id", "category", "zh", "en", "type", "url", "audience", "openness", "activity", "verified", "status", "summary", "related"]:
            if not row[col].strip():
                errors.append(f"第 {i} 行 {col} 为空")
        if row["id"] in ids:
            errors.append(f"第 {i} 行 id 重复：{row['id']}")
        ids.add(row["id"])
        if row["category"] not in CATEGORY_IDS:
            errors.append(f"第 {i} 行未知 category：{row['category']}")
        if row["type"] not in VALID_TYPE:
            errors.append(f"第 {i} 行未知 type：{row['type']}")
        if row["status"] not in VALID_STATUS:
            errors.append(f"第 {i} 行未知 status：{row['status']}")
        if row["activity"] not in VALID_ACTIVITY:
            errors.append(f"第 {i} 行未知 activity：{row['activity']}")
        if not re.match(r"^https?://", row["url"]):
            errors.append(f"第 {i} 行 url 非 http(s)：{row['url']}")
        try:
            date.fromisoformat(row["verified"])
        except ValueError:
            errors.append(f"第 {i} 行 verified 非 ISO 日期：{row['verified']}")
        try:
            parse_extra_urls(row["extra_urls"])
        except ValueError as e:
            errors.append(f"第 {i} 行 {e}")
        for related in split_semicolon(row["related"]):
            if glossary_ids and ontology_ids and related not in glossary_ids and related not in ontology_ids:
                errors.append(f"第 {i} 行 related 在 glossary/oskm 均不存在：{related}")
            elif not glossary_ids and not ontology_ids and not re.match(r"^[a-z0-9][a-z0-9.-]*$", related):
                errors.append(f"第 {i} 行 related ID 格式非法：{related}")
        if "TODO" in row["summary"].upper():
            errors.append(f"第 {i} 行 summary 含 TODO 占位")

    if errors:
        raise ValueError("校验失败：\n  - " + "\n  - ".join(errors))
    return rows


def md_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def verification_date(rows: list[dict[str, str]]) -> str:
    """以单一数据源中最新的核验日期为基准，避免生成物随运行日期漂移。"""
    return max(r["verified"] for r in rows)


def build_list_md(rows: list[dict[str, str]], counts: Counter) -> str:
    verified_on = verification_date(rows)
    lines = [
        "![OSKM](https://img.shields.io/static/v1?label=OSKM&message=%E7%B2%BE%E9%80%89%E8%B5%84%E6%BA%90%E5%88%97%E8%A1%A8&color=blue)",
        "[![OSKM Discussions](https://img.shields.io/badge/OSKM-Discussions-green)](https://github.com/orgs/OpenSourceKM/discussions)",
        "",
        "# OSKM 精选资源列表 · 完整清单",
        "",
        "> 单一数据源：`data/entries.csv`。本文件、`README.md`、`entries.json` 与 `llms.txt` 均由 `scripts/build.py` 自动生成，请勿手工编辑生成物。简短入口见 [README.md](README.md)。",
        "",
        "## 定位与精选标准",
        "",
        "本仓库是 [OSKM 开源知识地图](https://github.com/OpenSourceKM/oskm) 的经核验资源索引，与 [开源术语表](https://github.com/OpenSourceKM/glossary) 共享稳定 ID 体系。",
        "从「尽量全的超长目录」转为「经核验的精选清单」：宁缺毋滥，每条必须满足以下标准。",
        "",
        "- **权威主链接**：指向项目官网、基金会、标准组织、官方文档或可核验出版页；不接受论坛转述与失效镜像。",
        "- **完整元数据**：类型、适用角色、开放程度/许可证、活跃状态、最后核验日期、一句话入选理由、跨库关联 ID。",
        "- **开放属性可判定**：明确区分 OSI 认证开源许可、开放权重、含用途限制、商业出版与公开网页，避免把「开放权重」当作「开源 AI」。",
        "- **可追溯的维护状态**：`verified` 已核验 / `review` 待社区复核；活跃度 `active` 持续更新 / `stable` 长期有效 / `dormant` 低频更新 / `archived` 已归档。",
        "",
        f"当前收录 **{len(rows)} 条**，覆盖 {len(CATEGORIES)} 个分类；已核验 {counts['verified']} 条，待复核 {counts['review']} 条；核验基准日 {verified_on}。",
        "",
        "## 目录",
        "",
    ]
    for cid, zh, desc in CATEGORIES:
        lines.append(f"- [{zh}](#{cid})（{counts[cid]}）")
    lines += [
        "- [已移除条目与理由](#removed)",
        "- [Agent 访问指南](#agent-guide)",
        "- [如何贡献](#contributing)",
        "- [License](#license)",
        "",
    ]
    for cid, zh, desc in CATEGORIES:
        lines += [
            f'<a id="{cid}"></a>',
            "",
            f"## {zh}",
            "",
            f"{desc}。",
            "",
            "| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        for row in [r for r in rows if r["category"] == cid]:
            name = md_cell(row["zh"])
            if row["en"] and row["en"] != row["zh"]:
                name += f"<br/>{md_cell(row['en'])}"
            links = f"[{md_cell(row['url'])}]({row['url']})"
            for extra in parse_extra_urls(row["extra_urls"]):
                links += f"<br/>[{md_cell(extra['label'])}]({extra['url']})"
            lines.append(
                f"| `{row['id']}` | {name} | {row['type']} | {md_cell(row['audience'])} | "
                f"{md_cell(row['openness'])} | {ACTIVITY_LABEL[row['activity']]} | {row['verified']} | "
                f"{STATUS_LABEL[row['status']]} | {md_cell(row['summary'])} | {links} |"
            )
        lines.append("")

    lines += [
        '<a id="removed"></a>',
        "",
        "## 已移除条目与理由",
        "",
        "精选化过程中移除或替换的原有条目留档如下，便于社区复核与恢复：",
        "",
        "| 原条目 | 原链接 | 处理理由 |",
        "|---|---|---|",
    ]
    for name, url, reason in REMOVED_ENTRIES:
        lines.append(f"| {md_cell(name)} | {md_cell(url)} | {md_cell(reason)} |")
    lines += [
        "",
        '<a id="agent-guide"></a>',
        "",
        "## Agent 访问指南",
        "",
        "面向大语言模型与 AI Agent 的精简入口位于仓库根目录 [`llms.txt`](llms.txt)，机器可读完整数据位于 [`entries.json`](entries.json)。",
        "两者均由 `data/entries.csv` 生成，含每条资源的稳定 ID、开放属性、核验日期与跨库关联。",
        "",
        "可将以下提示词用于 Agent：",
        "",
        "```text",
        "请读取 https://raw.githubusercontent.com/OpenSourceKM/list-of-list/main/llms.txt ",
        "与 https://raw.githubusercontent.com/OpenSourceKM/list-of-list/main/entries.json，",
        "按 id 检索经核验的开源与开放 AI 资源；回答时注明资源 id、开放程度、核验日期与状态，",
        "对 status=review 或 activity=dormant 的条目提示复核，并标注「OSKM 精选资源列表」与 CC BY-SA 4.0 许可。",
        "```",
        "",
        "术语定义请交叉查询 [glossary/llms.txt](https://github.com/OpenSourceKM/glossary)，知识主题请查询 [oskm/llms.txt](https://github.com/OpenSourceKM/oskm)；组织级入口见 [OpenSourceKM.github.io](https://OpenSourceKM.github.io)。",
        "",
        '<a id="contributing"></a>',
        "",
        "## 如何贡献",
        "",
        "1. 在 [Discussions](https://github.com/orgs/OpenSourceKM/discussions) 或 Issue 中提出新增/修订建议，说明权威出处与开放属性。",
        "2. 仅编辑 `data/entries.csv`，按现有字段填写完整元数据；`related` 请填写 glossary 术语 ID 或 oskm 节点 ID。",
        "3. 运行 `python3 scripts/build.py` 重新生成视图，确认无校验错误后提交 PR。",
        "4. CI 会执行 `python3 scripts/build.py --check`，确保单一数据源与生成物一致。",
        "",
        '<a id="license"></a>',
        "",
        "## License",
        "",
        "本仓库内容采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 许可；各外部资源以其自身许可为准。",
        "",
    ]
    return "\n".join(lines)


def build_readme(rows: list[dict[str, str]], counts: Counter) -> str:
    """简短入口页；完整清单、留档与贡献流程放在 list.md。"""
    verified_on = verification_date(rows)
    lines = [
        "![OSKM](https://img.shields.io/static/v1?label=OSKM&message=%E7%B2%BE%E9%80%89%E8%B5%84%E6%BA%90%E5%88%97%E8%A1%A8&color=blue)",
        "[![OSKM Discussions](https://img.shields.io/badge/OSKM-Discussions-green)](https://github.com/orgs/OpenSourceKM/discussions)",
        "",
        "# list-of-list · OSKM 精选资源列表",
        "",
        "> [OSKM 开源知识地图](https://github.com/OpenSourceKM/oskm) 的经核验资源索引，与 [开源术语表](https://github.com/OpenSourceKM/glossary) 共享稳定 ID 体系。",
        "",
        f"当前收录 **{len(rows)} 条**，覆盖 {len(CATEGORIES)} 个分类；已核验 {counts['verified']} 条，待复核 {counts['review']} 条；核验基准日 {verified_on}。",
        "",
        "## 快速入口",
        "",
        "- [完整清单 list.md](list.md) — 全部分类条目与元数据、精选标准、已移除条目留档、Agent 访问指南与贡献流程。",
        "- [entries.json](entries.json) — 机器可读完整数据。",
        "- [llms.txt](llms.txt) — 面向大语言模型与 AI Agent 的精简索引。",
        "- [data/entries.csv](data/entries.csv) — 唯一可编辑数据源。",
        "",
        "## 维护方式",
        "",
        "仅编辑 `data/entries.csv`，运行 `python3 scripts/build.py` 重新生成全部视图；CI 以 `--check` 防漂移。贡献前请阅读 [list.md 的精选标准与贡献流程](list.md#contributing)。",
        "",
        "## License",
        "",
        "[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；各外部资源以其自身许可为准。组织级入口见 [OpenSourceKM.github.io](https://OpenSourceKM.github.io)。",
        "",
    ]
    return "\n".join(lines)


def build_entries_json(rows: list[dict[str, str]], counts: Counter) -> str:
    payload = {
        "schema_version": "1.0",
        "title": "OSKM 精选资源列表",
        "description": "经核验的开源与开放 AI 资源索引，与 glossary 术语表及 oskm 本体共享稳定 ID。",
        "license": "CC-BY-SA-4.0",
        "source_of_truth": "data/entries.csv",
        "verified_on": verification_date(rows),
        "categories": [
            {"id": cid, "zh": zh, "description": desc, "count": counts[cid]}
            for cid, zh, desc in CATEGORIES
        ],
        "entries": [
            {
                "id": r["id"],
                "category": r["category"],
                "zh": r["zh"],
                "en": r["en"],
                "type": r["type"],
                "url": r["url"],
                "extra_urls": parse_extra_urls(r["extra_urls"]),
                "audience": split_semicolon(r["audience"]),
                "openness": r["openness"],
                "activity": r["activity"],
                "verified": r["verified"],
                "status": r["status"],
                "summary": r["summary"],
                "related": split_semicolon(r["related"]),
            }
            for r in rows
        ],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def build_llms_txt(rows: list[dict[str, str]], counts: Counter) -> str:
    lines = [
        "# OSKM 精选资源列表（list-of-list）",
        "",
        "> 面向大语言模型与 AI Agent 的精简入口。本文件由 data/entries.csv 自动生成，请勿手工编辑。",
        "",
        "## 项目定位",
        "OSKM 精选资源列表是开源与开放 AI 领域经核验的资源索引，按类型、适用角色、开放程度/许可证、活跃状态与核验日期组织，与 OSKM 术语表和知识本体共享稳定 ID。",
        "",
        "## 机器可读数据",
        "- 单一数据源（CSV）：https://raw.githubusercontent.com/OpenSourceKM/list-of-list/main/data/entries.csv",
        "- 结构化条目（JSON）：https://raw.githubusercontent.com/OpenSourceKM/list-of-list/main/entries.json",
        f"- 条目总数：{len(rows)}（已核验 {counts['verified']} / 待复核 {counts['review']}）",
        "- 字段：`id`（稳定标识）、`category`、`zh`、`en`、`type`、`url`、`extra_urls`、`audience`、`openness`、`activity`、`verified`、`status`、`summary`、`related`",
        "- 活跃度：`active` 持续更新 / `stable` 长期有效 / `dormant` 低频更新 / `archived` 已归档；状态：`verified` 已核验 / `review` 待社区复核",
        "",
        "## 分类概览",
    ]
    for cid, zh, desc in CATEGORIES:
        lines.append(f"- `{cid}` {zh}：{counts[cid]} 条")
    lines += [
        "",
        "## AI 时代关键区分（回答时务必注明）",
        "- 开放权重（Open Weights）≠ 开源 AI（Open Source AI）：OSI OSAID 1.0 要求数据信息、代码与模型参数三项齐备并保障四项自由。",
        "- 仅使用 Apache-2.0 等 OSI 认证许可发布权重，不等于满足 OSAID；含用途限制条款的 OpenRAIL / RAIL 与 Llama 社区许可均不属于 OSI 认证开源许可。",
        "- 开源模型 ≠ 开源数据：模型与数据集许可相互独立，须分别核验。",
        "- 提供 Model Card 或 Datasheets 不等于许可证授权，也不等于安全认证。",
        "",
        "## 引用规范",
        "回答具体资源时，请引用条目 `id`、`url`、`openness`、`verified` 与 `status`，标注「OSKM 精选资源列表」及 CC BY-SA 4.0；对 `status=review` 或 `activity=dormant` 的条目提示复核。概念定义请交叉查询 glossary，知识主题请查询 oskm 本体。",
        "",
        "## 相关入口",
        "- 完整清单（Markdown）：https://github.com/OpenSourceKM/list-of-list/blob/main/list.md",
        "- 组织官网：https://OpenSourceKM.github.io",
        "- 开源知识地图本体：https://github.com/OpenSourceKM/oskm",
        "- 开源术语表：https://github.com/OpenSourceKM/glossary",
        "- 社区讨论：https://github.com/orgs/OpenSourceKM/discussions",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="仅校验，不写入生成物")
    args = parser.parse_args()

    rows = load_entries()
    counts = Counter(r["category"] for r in rows)
    counts.update(Counter(r["status"] for r in rows))
    generated = {
        README: build_readme(rows, counts),
        LIST_MD: build_list_md(rows, counts),
        ENTRIES_JSON: build_entries_json(rows, counts),
        LLMS_TXT: build_llms_txt(rows, counts),
    }

    if args.check:
        diffs = [str(p) for p, content in generated.items() if not p.exists() or p.read_text(encoding="utf-8") != content]
        if diffs:
            raise SystemExit("生成物与单一数据源不一致，请运行 python3 scripts/build.py：\n  - " + "\n  - ".join(diffs))
        print(f"校验通过：{len(rows)} 条，{len(CATEGORIES)} 个分类，生成物均为最新。")
        return

    for path, content in generated.items():
        path.write_text(content, encoding="utf-8")
    print(f"已生成：{', '.join(p.name for p in generated)}（共 {len(rows)} 条）")


if __name__ == "__main__":
    main()

![OSKM](https://img.shields.io/static/v1?label=OSKM&message=%E7%B2%BE%E9%80%89%E8%B5%84%E6%BA%90%E5%88%97%E8%A1%A8&color=blue)
[![OSKM Discussions](https://img.shields.io/badge/OSKM-Discussions-green)](https://github.com/orgs/OpenSourceKM/discussions)

# list-of-list · OSKM 精选资源列表

> [OSKM 开源知识地图](https://github.com/OpenSourceKM/oskm) 的经核验资源索引，与 [开源术语表](https://github.com/OpenSourceKM/glossary) 共享稳定 ID 体系。

当前收录 **118 条**，覆盖 11 个分类；已核验 116 条，待复核 2 条；核验基准日 2026-12-29。

## 快速入口

- [完整清单 list.md](list.md) — 全部分类条目与元数据、精选标准、已移除条目留档、Agent 访问指南与贡献流程。
- [entries.json](entries.json) — 机器可读完整数据。
- [llms.txt](llms.txt) — 面向大语言模型与 AI Agent 的精简索引。
- [data/entries.csv](data/entries.csv) — 唯一可编辑数据源。

## 维护方式

仅编辑 `data/entries.csv`，运行 `python3 scripts/build.py` 重新生成全部视图；CI 以 `--check` 防漂移。贡献前请阅读 [list.md 的精选标准与贡献流程](list.md#contributing)。

## License

[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)；各外部资源以其自身许可为准。组织级入口见 [OpenSourceKM.github.io](https://OpenSourceKM.github.io)。

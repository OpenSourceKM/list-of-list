![OSKM](https://img.shields.io/static/v1?label=OSKM&message=%E7%B2%BE%E9%80%89%E8%B5%84%E6%BA%90%E5%88%97%E8%A1%A8&color=blue)
[![OSKM Discussions](https://img.shields.io/badge/OSKM-Discussions-green)](https://github.com/orgs/OpenSourceKM/discussions)

# OSKM 精选资源列表 · 完整清单

> 单一数据源：`data/entries.csv`。本文件、`README.md`、`entries.json` 与 `llms.txt` 均由 `scripts/build.py` 自动生成，请勿手工编辑生成物。简短入口见 [README.md](README.md)。

## 定位与精选标准

本仓库是 [OSKM 开源知识地图](https://github.com/OpenSourceKM/oskm) 的经核验资源索引，与 [开源术语表](https://github.com/OpenSourceKM/glossary) 共享稳定 ID 体系。
从「尽量全的超长目录」转为「经核验的精选清单」：宁缺毋滥，每条必须满足以下标准。

- **权威主链接**：指向项目官网、基金会、标准组织、官方文档或可核验出版页；不接受论坛转述与失效镜像。
- **完整元数据**：类型、适用角色、开放程度/许可证、活跃状态、最后核验日期、一句话入选理由、跨库关联 ID。
- **开放属性可判定**：明确区分 OSI 认证开源许可、开放权重、含用途限制、商业出版与公开网页，避免把「开放权重」当作「开源 AI」。
- **可追溯的维护状态**：`verified` 已核验 / `review` 待社区复核；活跃度 `active` 持续更新 / `stable` 长期有效 / `dormant` 低频更新 / `archived` 已归档。

当前收录 **118 条**，覆盖 11 个分类；已核验 116 条，待复核 2 条；核验基准日 2026-12-29。

## 目录

- [开源指南与课程](#guides)（8）
- [开源赛事与导师项目](#programs)（6）
- [三方开源组织](#organizations)（32）
- [开源许可证与选择器](#licenses)（10）
- [开源图书](#books)（14）
- [开源主题影视与视听节目](#media)（3）
- [开源文化、科普与艺术项目](#culture)（4）
- [开放模型与数据集（按 OSAID 分层）](#open-ai)（14）
- [模型与数据许可证对照](#ai-licenses)（7）
- [AI 治理与合规框架](#ai-governance)（9）
- [OSPO 自动化工具与 Agent 实践](#ospo-tools)（11）
- [已移除条目与理由](#removed)
- [Agent 访问指南](#agent-guide)
- [如何贡献](#contributing)
- [License](#license)

<a id="guides"></a>

## 开源指南与课程

面向个人、企业与教育科研的入门指南、治理手册与课程体系。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `guide-opensource-guide` | GitHub 开源指南<br/>Open Source Guides | guide | 个人;企业;教育科研 | 公开网页（CC BY 4.0） | 持续更新 | 2026-12-29 | 已核验 | 面向贡献者、维护者与企业决策者的入门指南，是 OSKM 角色用例框架的基础参考。 | [https://opensource.guide/](https://opensource.guide/)<br/>[官方中文版](https://opensource.guide/zh-hans/)<br/>[开源之道译本](https://opensourceway.community/open-source-guide/) |
| `guide-lf-guides` | Linux 基金会开源指南<br/>Linux Foundation Open Source Guides | guide | 企业;基金会;服务商 | 公开网页 | 持续更新 | 2026-12-29 | 已核验 | 面向组织与项目的治理、合规与入门材料集合，适合 OSPO 建立基线。 | [https://www.linuxfoundation.org/resources/open-source-guides](https://www.linuxfoundation.org/resources/open-source-guides) |
| `guide-google-style` | Google 开源项目风格指南（中文版）<br/>Google Style Guides | guide | 个人;教育科研 | 社区译本 | 长期有效 | 2026-12-29 | 已核验 | 代码风格与工程规范参考，帮助新人建立协作时的格式共识。 | [https://zh-google-styleguide.readthedocs.io/en/latest/](https://zh-google-styleguide.readthedocs.io/en/latest/) |
| `guide-todo-guides` | TODO Group 指南<br/>TODO Group Guides | guide | 企业;基金会;服务商 | 公开网页 | 持续更新 | 2026-12-29 | 已核验 | OSPO 建设与开源项目治理的实操手册集合，含政策、社区与度量指南。 | [https://todogroup.org/guides/](https://todogroup.org/guides/) |
| `guide-oschina` | Gitee 开源指北<br/>开源指北 | guide | 个人;教育科研 | 公开仓库 | 低频更新 | 2026-12-29 | 已核验 | 中文开源入门与项目托管实践资料；原 Pages 地址已失效，现指向 Gitee 仓库。 | [https://gitee.com/oschina/opensource-guide](https://gitee.com/oschina/opensource-guide) |
| `guide-kaiyuanshe-book` | 开源社开源培训课程<br/>开源培训课程 | course | 个人;教育科研 | 开放教材 | 长期有效 | 2026-12-29 | 已核验 | 中文开源知识体系课程材料，适合教学与自学。 | [https://kaiyuanshe.github.io/oss-book/](https://kaiyuanshe.github.io/oss-book/) |
| `guide-kaiyuanshe-undergrad` | 面向大学生的开源教程<br/>open_source_trainning_undergraduate | course | 教育科研;个人 | 开源仓库 | 低频更新 | 2026-12-29 | 已核验 | 面向高校的开源入门课程仓库（目录名保留原始拼写），建议结合最新工具链使用。 | [https://github.com/kaiyuanshe/open_source_trainning_undergraduate](https://github.com/kaiyuanshe/open_source_trainning_undergraduate) |
| `guide-openatom-course` | 开放原子校源行课程体系 | course | 教育科研;个人 | 公开课程资料 | 持续更新 | 2026-12-29 | 已核验 | 覆盖源文化、源规律、源战略、源技能、源教育的中文开源课程体系。 | [https://gitee.com/openatom-university/osstheory-fundamental/tree/master/%E5%BC%80%E6%94%BE%E5%8E%9F%E5%AD%90%E6%A0%A1%E6%BA%90%E8%A1%8C%E8%AF%BE%E7%A8%8B%E4%BD%93%E7%B3%BB](https://gitee.com/openatom-university/osstheory-fundamental/tree/master/%E5%BC%80%E6%94%BE%E5%8E%9F%E5%AD%90%E6%A0%A1%E6%BA%90%E8%A1%8C%E8%AF%BE%E7%A8%8B%E4%BD%93%E7%B3%BB) |

<a id="programs"></a>

## 开源赛事与导师项目

可报名的开源实习、导师计划与年度贡献活动。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `program-gsoc` | Google 编程之夏<br/>Google Summer of Code (GSoC) | program | 个人;教育科研;基金会 | 带薪导师计划 | 持续更新 | 2026-12-29 | 已核验 | 最知名的开源导师项目，连接学生与开源组织完成夏季开发。 | [https://summerofcode.withgoogle.com/](https://summerofcode.withgoogle.com/) |
| `program-hacktoberfest` | Hacktoberfest 十月黑客节<br/>Hacktoberfest | program | 个人;媒体社区 | 年度贡献活动 | 持续更新 | 2026-12-29 | 已核验 | 每年十月鼓励首次贡献者提交开源 PR 的全球活动，适合入门。 | [https://hacktoberfest.com/](https://hacktoberfest.com/) |
| `program-lfn-mentorship` | LFN 导师计划<br/>LFN Mentorship Program | program | 个人;基金会 | 导师计划 | 低频更新 | 2026-12-29 | 已核验 | Linux 基金会网络领域的开源导师项目，页面更新较少，参与前需核对当期开放情况。 | [https://wiki.lfnetworking.org/display/LN/LFN+Mentorship+Program](https://wiki.lfnetworking.org/display/LN/LFN+Mentorship+Program) |
| `program-mlh-fellowship` | MLH Fellowship<br/>Major League Hacking Fellowship | program | 个人;教育科研 | 远程带薪计划 | 持续更新 | 2026-12-29 | 已核验 | 12 周远程带薪开源软件工程实践计划，面向学生与转行者。 | [https://fellowship.mlh.io/](https://fellowship.mlh.io/) |
| `program-outreachy` | Outreachy | program | 个人;教育科研 | 远程带薪实习 | 持续更新 | 2026-12-29 | 已核验 | 面向代表性不足群体的 3 个月带薪开源与开放科学实习计划。 | [https://www.outreachy.org/](https://www.outreachy.org/) |
| `program-ospp-list` | 开源导师项目索引<br/>Open Source Programs (SOP/WoC) | index | 个人;教育科研 | 开源索引 | 低频更新 | 2026-12-29 | 待复核 | 汇总 Summer/Winter of Code 等项目的社区索引；维护频率较低，当期信息以各项目官网为准。 | [https://github.com/tapaswenipathak/Open-Source-Programs](https://github.com/tapaswenipathak/Open-Source-Programs) |

<a id="organizations"></a>

## 三方开源组织

具公共治理或标准职能的国际与国内开源基金会、联盟。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `org-fsf` | 自由软件基金会<br/>Free Software Foundation (FSF) | organization | 基金会;个人 | 非营利组织 | 持续更新 | 2026-12-29 | 已核验 | 1985 年成立，自由软件运动与 GNU 项目的发起组织，提出自由软件四项自由。 | [https://www.fsf.org/about/](https://www.fsf.org/about/)<br/>[GNU 项目](https://www.gnu.org/) |
| `org-opengroup` | The Open Group | organization | 企业;服务商 | 行业联盟 | 持续更新 | 2026-12-29 | 已核验 | 1988 年由 Open Software Foundation 演进而来，维护 UNIX 等开放标准与认证。 | [https://www.opengroup.org/](https://www.opengroup.org/) |
| `org-osi` | 开放源代码促进会<br/>Open Source Initiative (OSI) | organization | 基金会;企业;政府;模型发布者 | 标准制定组织 | 持续更新 | 2026-12-29 | 已核验 | 《开源定义》与《开源 AI 定义 1.0》的发布维护机构，是判定「什么算开源」的权威出处。 | [https://opensource.org/about](https://opensource.org/about)<br/>[开源定义 OSD](https://opensource.org/osd)<br/>[开源 AI 定义 OSAID 1.0](https://opensource.org/ai/open-source-ai-definition) |
| `org-apache` | Apache 软件基金会<br/>Apache Software Foundation (ASF) | organization | 基金会;企业;个人 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 1999 年成立，以社区治理（The Apache Way）与 Apache-2.0 许可著称。 | [https://www.apache.org/foundation/](https://www.apache.org/foundation/) |
| `org-linux-foundation` | Linux 基金会<br/>Linux Foundation | organization | 企业;基金会;服务商 | 非营利联盟 | 持续更新 | 2026-12-29 | 已核验 | 2000 年成立，托管大量基础设施与新兴技术协作项目，下设 CNCF、OpenSSF 等子基金会。 | [https://www.linuxfoundation.org/about](https://www.linuxfoundation.org/about) |
| `org-cncf` | 云原生计算基金会<br/>Cloud Native Computing Foundation (CNCF) | organization | 企业;基金会;服务商 | LF 子基金会 | 持续更新 | 2026-12-29 | 已核验 | 2015 年成立，托管 Kubernetes 等云原生生态项目。 | [https://www.cncf.io/](https://www.cncf.io/) |
| `org-hyperledger` | 超级账本<br/>Hyperledger | organization | 企业;基金会 | LF 子基金会 | 持续更新 | 2026-12-29 | 已核验 | Linux 基金会旗下企业级区块链与分布式账本协作项目。 | [https://www.hyperledger.org/](https://www.hyperledger.org/) |
| `org-todo` | TODO Group | organization | 企业;基金会 | LF 专项社区 | 持续更新 | 2026-12-29 | 已核验 | 由 OSPO 实践者组成的社区，产出 OSPO 治理指南与度量材料。 | [https://todogroup.org/](https://todogroup.org/) |
| `org-openssf` | 开源安全基金会<br/>Open Source Security Foundation (OpenSSF) | organization | 企业;基金会;服务商 | LF 子基金会 | 持续更新 | 2026-12-29 | 已核验 | 2020 年成立，聚焦开源供应链安全、Scorecard、SLSA 等工具与规范。 | [https://openssf.org/](https://openssf.org/) |
| `org-tars` | TARS 基金会<br/>TARS Foundation | organization | 企业;基金会 | LF 子基金会 | 持续更新 | 2026-12-29 | 已核验 | 2020 年成立，面向微服务与云原生服务框架的开源基金会。 | [https://www.tarscloud.org/](https://www.tarscloud.org/) |
| `org-finos` | FINOS 金融科技开源基金会<br/>Fintech Open Source Foundation | organization | 企业;基金会 | LF 子基金会 | 持续更新 | 2026-12-29 | 已核验 | 面向金融行业的开源协作基金会，提供金融合规与治理框架。 | [https://www.finos.org/](https://www.finos.org/) |
| `org-openjs` | OpenJS 基金会<br/>OpenJS Foundation | organization | 企业;基金会;个人 | LF 子基金会 | 持续更新 | 2026-12-29 | 已核验 | 2019 年成立，托管 Node.js、jQuery 等 JavaScript 生态项目。 | [https://openjsf.org/](https://openjsf.org/) |
| `org-gnome` | GNOME 基金会<br/>GNOME Foundation | organization | 基金会;个人;媒体社区 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 2000 年成立，支持 GNOME 桌面与自由软件开发；已替换失效的旧地址。 | [https://foundation.gnome.org/](https://foundation.gnome.org/) |
| `org-mozilla` | Mozilla 基金会<br/>Mozilla Foundation | organization | 基金会;个人 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 2003 年成立，推动开放网络与 Mozilla 项目的公共使命。 | [https://www.mozilla.org/about/](https://www.mozilla.org/about/) |
| `org-eclipse` | Eclipse 基金会<br/>Eclipse Foundation | organization | 企业;基金会 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 2004 年成立，以规范化治理与 Eclipse 许可证体系支持开放协作。 | [https://www.eclipse.org/org/foundation/](https://www.eclipse.org/org/foundation/) |
| `org-blender` | Blender 基金会<br/>Blender Foundation | organization | 个人;基金会;媒体社区 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 2006 年成立，维护开放三维创作套件 Blender 与开源电影项目。 | [https://www.blender.org/foundation/](https://www.blender.org/foundation/) |
| `org-dotnet` | .NET 基金会<br/>.NET Foundation | organization | 企业;个人;基金会 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 2014 年成立，支持 .NET 开源生态与社区治理。 | [https://www.dotnetfoundation.org/](https://www.dotnetfoundation.org/) |
| `org-riscv` | RISC-V 基金会<br/>RISC-V International | organization | 企业;基金会;服务商 | 标准组织 | 持续更新 | 2026-12-29 | 已核验 | 2015 年成立，维护开放指令集架构 RISC-V 规范。 | [https://riscv.org/](https://riscv.org/) |
| `org-aswf` | 学院软件基金会<br/>Academy Software Foundation (ASWF) | organization | 企业;基金会;媒体社区 | LF 子基金会 | 持续更新 | 2026-12-29 | 已核验 | 2018 年成立，服务影视与视觉效果行业的开源软件协作。 | [https://www.aswf.io/](https://www.aswf.io/) |
| `org-openatom` | 开放原子开源基金会<br/>OpenAtom Foundation | organization | 企业;基金会;政府;个人 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 2020 年成立，国内开源基金会，托管 OpenHarmony、openEuler 等项目并推动开源教育。 | [https://www.openatom.org/](https://www.openatom.org/) |
| `org-rust` | Rust 基金会<br/>Rust Foundation | organization | 企业;基金会;个人 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 2021 年成立，维护 Rust 语言生态、商标与基础设施。 | [https://www.rustfoundation.org/](https://www.rustfoundation.org/) |
| `org-openinfra` | 开源基础设施基金会<br/>OpenInfra Foundation | organization | 企业;基金会;服务商 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 由 OpenStack 基金会演进而来，维护 OpenStack 与开源基础设施生态。 | [https://www.openinfra.dev/](https://www.openinfra.dev/) |
| `org-psf` | Python 软件基金会<br/>Python Software Foundation (PSF) | organization | 基金会;个人;教育科研 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 维护 Python 语言、CPython 与 PyPI 等核心公共基础设施。 | [https://www.python.org/psf-landing/](https://www.python.org/psf-landing/) |
| `org-sfc` | 软件自由管理委员会<br/>Software Freedom Conservancy | organization | 基金会;个人 | 非营利组织 | 持续更新 | 2026-12-29 | 已核验 | 为自由与开源项目提供财务、法律与基础设施托管服务。 | [https://sfconservancy.org/](https://sfconservancy.org/) |
| `org-spi` | Software in the Public Interest<br/>Software in the Public Interest (SPI) | organization | 基金会;个人 | 非营利组织 | 持续更新 | 2026-12-29 | 已核验 | 为 Debian 等自由软件项目提供法务与财务托管。 | [https://www.spi-inc.org/](https://www.spi-inc.org/) |
| `org-owasp` | OWASP 基金会<br/>OWASP Foundation | organization | 企业;个人;服务商 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 开放 Web 应用安全社区，维护 OWASP Top 10 等公开安全知识。 | [https://owasp.org/](https://owasp.org/) |
| `org-fsfe` | 欧洲自由软件基金会<br/>Free Software Foundation Europe | organization | 基金会;个人;政府 | 非营利组织 | 持续更新 | 2026-12-29 | 已核验 | 在欧洲推动自由软件政策、法律与公共采购倡导，并维护 REUSE 规范。 | [https://fsfe.org/](https://fsfe.org/) |
| `org-osgeo` | 开源地理空间基金会<br/>Open Source Geospatial Foundation (OSGeo) | organization | 基金会;教育科研;政府 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 支持开放地理空间数据与软件；已替换失效的旧 about 页面。 | [https://www.osgeo.org/about/](https://www.osgeo.org/about/) |
| `org-oasis` | OASIS Open | organization | 企业;基金会;服务商 | 标准组织 | 持续更新 | 2026-12-29 | 已核验 | 推动开放标准与开放治理，托管 SPDX 等规范。 | [https://www.oasis-open.org/](https://www.oasis-open.org/) |
| `org-open-bio` | 开放生物信息基金会<br/>Open Bioinformatics Foundation | organization | 教育科研;个人 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 支持生物信息学开放工具与社区协作。 | [https://www.open-bio.org/](https://www.open-bio.org/) |
| `org-tdf` | The Document Foundation | organization | 个人;企业;政府 | 非营利基金会 | 持续更新 | 2026-12-29 | 已核验 | 维护 LibreOffice 自由办公软件套件。 | [https://www.documentfoundation.org/](https://www.documentfoundation.org/) |
| `org-kde` | KDE e.V. | organization | 基金会;个人;媒体社区 | 非营利组织 | 持续更新 | 2026-12-29 | 已核验 | 支持 KDE 社区与自由桌面软件的法律与财务主体。 | [https://ev.kde.org/](https://ev.kde.org/) |

<a id="licenses"></a>

## 开源许可证与选择器

主流 OSI 认证许可、内容许可与权威清单工具。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `lic-apache-2.0` | Apache License 2.0<br/>Apache-2.0 | license | 个人;企业;模型发布者 | OSI 认证许可 | 持续更新 | 2026-12-29 | 已核验 | 宽松型许可，含显式专利授权与专利报复条款，企业与模型权重采用率最高之一。 | [https://www.apache.org/licenses/LICENSE-2.0](https://www.apache.org/licenses/LICENSE-2.0)<br/>[条款解读](https://choosealicense.com/licenses/apache-2.0/) |
| `lic-mit` | MIT License<br/>MIT | license | 个人;企业;模型发布者 | OSI 认证许可 | 长期有效 | 2026-12-29 | 已核验 | 极简宽松许可，仅要求保留版权与许可声明，无 copyleft 义务。 | [https://choosealicense.com/licenses/mit/](https://choosealicense.com/licenses/mit/) |
| `lic-bsd-3` | BSD 3-Clause License<br/>BSD-3-Clause | license | 个人;企业 | OSI 认证许可 | 长期有效 | 2026-12-29 | 已核验 | 宽松许可，额外禁止使用贡献者名称背书派生产品。 | [https://choosealicense.com/licenses/bsd-3-clause/](https://choosealicense.com/licenses/bsd-3-clause/) |
| `lic-epl-2` | Eclipse Public License 2.0<br/>EPL-2.0 | license | 企业;基金会 | OSI 认证许可（弱 copyleft） | 长期有效 | 2026-12-29 | 已核验 | 文件级弱 copyleft，含专利授权，适合企业与基金会协作项目。 | [https://www.eclipse.org/legal/epl-2.0/](https://www.eclipse.org/legal/epl-2.0/) |
| `lic-mpl-2` | Mozilla Public License 2.0<br/>MPL-2.0 | license | 个人;企业 | OSI 认证许可（弱 copyleft） | 长期有效 | 2026-12-29 | 已核验 | 文件级弱 copyleft，允许与专有代码在同一产品中组合。 | [https://www.mozilla.org/en-US/MPL/2.0/](https://www.mozilla.org/en-US/MPL/2.0/) |
| `lic-gpl-family` | GNU GPL 与 LGPL 许可族<br/>GPL-2.0 / GPL-3.0 / LGPL | license | 个人;企业;教育科研 | OSI 认证许可（强/弱 copyleft） | 持续更新 | 2026-12-29 | 已核验 | 强 copyleft 与库级弱 copyleft 系列；分发衍生作品时须履行相应开源义务。 | [https://www.gnu.org/licenses/](https://www.gnu.org/licenses/)<br/>[GNU 许可对照表](https://www.gnu.org/licenses/license-list.html) |
| `lic-cc` | Creative Commons 许可族<br/>CC0 / CC BY / CC BY-SA 等 | license | 个人;教育科研;媒体社区 | 内容许可（部分不符合 OSD） | 持续更新 | 2026-12-29 | 已核验 | 适用于文档、数据、音视频与作品；CC BY-NC / ND 等限制条款不符合开源定义，不应用于软件开源。 | [https://creativecommons.org/licenses/](https://creativecommons.org/licenses/) |
| `lic-osi-list` | OSI 认证许可证清单<br/>OSI Approved Licenses | index | 个人;企业;政府;模型发布者 | 权威清单 | 持续更新 | 2026-12-29 | 已核验 | 判定「是否开源许可」的第一手来源，附 SPDX 标识符。 | [https://opensource.org/licenses/](https://opensource.org/licenses/)<br/>[按类别](https://opensource.org/licenses/category)<br/>[字母序](https://opensource.org/licenses/alphabetical) |
| `lic-choosealicense` | Choose a License | tool | 个人;企业 | 选型工具 | 持续更新 | 2026-12-29 | 已核验 | GitHub 提供的许可证选择与条款对照工具，适合快速初筛。 | [https://choosealicense.com/](https://choosealicense.com/)<br/>[条款附录](https://choosealicense.com/appendix/) |
| `lic-spdx-list` | SPDX 许可证列表<br/>SPDX License List | index | 企业;服务商;AI 治理与合规团队 | 标准清单 | 持续更新 | 2026-12-29 | 已核验 | 机器可读的许可证标识符与异常列表，是 SBOM 与自动化合规的基础。 | [https://spdx.dev/specifications/](https://spdx.dev/specifications/) |

<a id="books"></a>

## 开源图书

经核验出版信息的开源历史、治理、社区与商业著作。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `book-cathedral-bazaar` | 大教堂与集市<br/>The Cathedral and the Bazaar | book | 个人;企业;媒体社区 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Eric S. Raymond 著，卫剑钒译；开源协作模式与「 Linus 定律」的经典源头。 | [https://book.douban.com/subject/25881855/](https://book.douban.com/subject/25881855/) |
| `book-working-in-public` | Working in Public<br/>Working in Public: The Making and Maintenance of Open Source Software | book | 个人;企业;基金会 | 商业出版（X-lab 译本） | 长期有效 | 2026-12-29 | 已核验 | Nadia Eghbal 著，分析开源项目的维护结构、注意力经济与可持续性。 | [https://book.douban.com/subject/36199828/](https://book.douban.com/subject/36199828/) |
| `book-art-of-community` | 社区运营的艺术（第二版）<br/>The Art of Community | book | 个人;基金会;媒体社区 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Jono Bacon 著，系统梳理在线与开源社区的参与、治理与运营方法。 | [https://book.douban.com/subject/26976995/](https://book.douban.com/subject/26976995/) |
| `book-people-powered` | 用户共创<br/>People Powered | book | 企业;基金会;媒体社区 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Jono Bacon 著，聚焦以社区共创方式组织产品与协作。 | [https://book.douban.com/subject/35531548/](https://book.douban.com/subject/35531548/) |
| `book-how-oss-ate-software` | 拥抱开源（第 2 版）<br/>How Open Source Ate Software | book | 企业;个人 | 商业出版（X-lab 译本） | 长期有效 | 2026-12-29 | 已核验 | Gordon Haff 著，回顾开源如何成为软件产业 default 模式及其商业逻辑。 | [https://book.douban.com/subject/36110140/](https://book.douban.com/subject/36110140/) |
| `book-success-of-open-source` | 开源的成功之路<br/>The Success of Open Source | book | 教育科研;企业 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Steven Weber 著，从政治经济学视角解释开源协作的兴起与制度条件。 | [https://book.douban.com/subject/2153786/](https://book.douban.com/subject/2153786/) |
| `book-hackers-and-painters` | 黑客与画家<br/>Hackers and Painters | book | 个人;教育科研 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Paul Graham 著，关于程序员思维方式与创造力的经典随笔集。 | [https://book.douban.com/subject/6021440/](https://book.douban.com/subject/6021440/) |
| `book-hackers` | 黑客：计算机革命的英雄<br/>Hackers: Heroes of the Computer Revolution | book | 个人;媒体社区 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Steven Levy 著，记录早期黑客文化与自由共享精神的源头。 | [https://book.douban.com/subject/6860890/](https://book.douban.com/subject/6860890/) |
| `book-free-as-in-freedom` | 若为自由故<br/>Free as in Freedom: Richard Stallman's Crusade for Free Software | book | 个人;教育科研 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Sam Williams 著，Richard Stallman 传记，理解自由软件运动的关键背景。 | [https://book.douban.com/subject/26314527/](https://book.douban.com/subject/26314527/) |
| `book-open-organization` | 开放式组织<br/>The Open Organization | book | 企业;基金会 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Jim Whitehurst 著，探讨开放参与、透明治理在大型组织中的实践。 | [https://book.douban.com/subject/26894636/](https://book.douban.com/subject/26894636/) |
| `book-hacker-ethic` | 黑客伦理与信息时代精神<br/>The Hacker Ethic and the Spirit of the Information Age | book | 个人;教育科研 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Pekka Himanen 著，提出以热爱、自由与共享为核心的信息时代工作伦理。 | [https://book.douban.com/subject/1071093/](https://book.douban.com/subject/1071093/) |
| `book-just-for-fun` | 只是为了好玩<br/>Just for Fun: The Story of an Accidental Revolutionary | book | 个人;媒体社区 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | Linus Torvalds 与 David Diamond 著，回顾 Linux 与 Git 诞生过程。 | [https://book.douban.com/subject/25930025/](https://book.douban.com/subject/25930025/) |
| `book-oss-mystery` | 开源之迷 | book | 个人;教育科研;媒体社区 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | 适兕著，中文语境下对开源历史、文化与商业的梳理。 | [https://book.douban.com/subject/35716759/](https://book.douban.com/subject/35716759/) |
| `book-oss-culture-china` | 开源文化在中国 | book | 教育科研;媒体社区;政府 | 商业出版 | 长期有效 | 2026-12-29 | 已核验 | 范小青著，记录中国开源社区与开源文化的发展脉络。 | [https://book.douban.com/subject/36022318/](https://book.douban.com/subject/36022318/) |

<a id="media"></a>

## 开源主题影视与视听节目

记录开源运动与计算历史的纪录片。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `media-triumph-of-nerds` | 书呆子的胜利：意外帝国的崛起<br/>Triumph of the Nerds: The Rise of Accidental Empires | media | 个人;媒体社区 | 商业影视 | 长期有效 | 2026-12-29 | 已核验 | 1996 年纪录片，讲述个人计算机产业兴起与开放协作的早期历史。 | [https://movie.douban.com/subject/2993935/?from=subject-page](https://movie.douban.com/subject/2993935/?from=subject-page) |
| `media-the-code` | 代码<br/>The Code | media | 个人;媒体社区 | 商业影视 | 长期有效 | 2026-12-29 | 已核验 | 2001 年纪录片，围绕开源与专有软件之争展开。 | [https://movie.douban.com/subject/1418357/](https://movie.douban.com/subject/1418357/) |
| `media-revolution-os` | 操作系统革命<br/>Revolution OS | media | 个人;媒体社区 | 商业影视 | 长期有效 | 2026-12-29 | 已核验 | 2001 年纪录片，聚焦 GNU、Linux 与自由软件运动的关键人物。 | [https://movie.douban.com/subject/1437389/](https://movie.douban.com/subject/1437389/) |

<a id="culture"></a>

## 开源文化、科普与艺术项目

人物档案、科普资料与开源艺术项目。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `culture-faces-of-open-source` | Faces of Open Source | culture | 个人;媒体社区;基金会 | 公开人物档案 | 长期有效 | 2026-12-29 | 已核验 | 以人物故事呈现开源社区的贡献者群像，适合科普与传播。 | [https://www.facesofopensource.com/](https://www.facesofopensource.com/) |
| `culture-art-is-open-source` | Art is Open Source<br/>Art is Open Source (AOS) | culture | 个人;媒体社区 | 开放艺术项目 | 低频更新 | 2026-12-29 | 已核验 | 将开源协作方法延伸至艺术与社会创新的跨学科项目。 | [https://www.artisopensource.net/](https://www.artisopensource.net/) |
| `culture-opensource-art` | opensource-art | culture | 个人;媒体社区;教育科研 | 开放索引 | 低频更新 | 2026-12-29 | 已核验 | 开源艺术与创意作品的社区整理列表。 | [https://vsoch.github.io/opensource-art/](https://vsoch.github.io/opensource-art/) |
| `culture-gotc-gallery` | GOTC 开源长廊<br/>GOTC Open Source Gallery | culture | 个人;教育科研;媒体社区 | 公开资料库 | 持续更新 | 2026-12-29 | 已核验 | 梳理开源起源、国内开源发展与国际开源趋势的中文图文资料。 | [https://gitee.com/oschina/gotc-open-source-gallery/](https://gitee.com/oschina/gotc-open-source-gallery/) |

<a id="open-ai"></a>

## 开放模型与数据集（按 OSAID 分层）

按 OSI OSAID 1.0 开放程度分层的模型、数据集与元数据规范。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `ai-osaid-def` | 开源 AI 定义 1.0<br/>Open Source AI Definition 1.0 (OSAID) | definition | 模型发布者;企业;AI 治理与合规团队 | 权威定义 | 持续更新 | 2026-12-29 | 已核验 | 分层判定依据：须在 OSI 认可条款下提供数据信息、代码与模型参数，并保障四项自由。 | [https://opensource.org/ai/open-source-ai-definition](https://opensource.org/ai/open-source-ai-definition) |
| `ai-open-weights` | OSI：开放权重辨析<br/>Open Weights: not quite what you've been told | definition | 模型发布者;企业;AI 治理与合规团队 | 权威辨析 | 持续更新 | 2026-12-29 | 已核验 | 解释「开放权重 ≠ 开源 AI」，是评估模型开放程度时最常引用的官方辨析。 | [https://opensource.org/ai/open-weights](https://opensource.org/ai/open-weights) |
| `ai-hf-models` | Hugging Face 模型 Hub<br/>Hugging Face Models | index | 个人;企业;模型发布者 | 开放模型索引 | 持续更新 | 2026-12-29 | 已核验 | 可按许可证筛选的开放模型目录；许可证标签不等于 OSAID 合规，须逐项核验数据信息。 | [https://huggingface.co/models](https://huggingface.co/models) |
| `ai-hf-datasets` | Hugging Face 数据集 Hub<br/>Hugging Face Datasets | index | 个人;教育科研;模型发布者 | 开放数据集索引 | 持续更新 | 2026-12-29 | 已核验 | 可按许可证与任务筛选的公开数据集目录，使用前须核验授权与来源合法性。 | [https://huggingface.co/datasets](https://huggingface.co/datasets) |
| `ai-olmo` | OLMo 开放语言模型<br/>OLMo (Allen Institute for AI) | model | 模型发布者;教育科研;企业 | Apache-2.0 + 公开训练数据信息 | 持续更新 | 2026-12-29 | 已核验 | 开放程度接近 OSAID 要求的代表系列：公开权重、训练代码与 Dolma 语料，可作对照样本（是否完全符合以逐版核验为准）。 | [https://allenai.org/olmo](https://allenai.org/olmo)<br/>[模型仓库](https://huggingface.co/allenai/OLMo-2-0425-1B) |
| `ai-mistral-7b` | Mistral 7B | model | 个人;企业;模型发布者 | Apache-2.0（开放权重，非 OSAID） | 持续更新 | 2026-12-29 | 已核验 | 以 Apache-2.0 发布权重与推理代码的代表模型，但训练数据信息未完整公开，按 OSAID 属开放权重。 | [https://huggingface.co/mistralai/Mistral-7B-v0.1](https://huggingface.co/mistralai/Mistral-7B-v0.1) |
| `ai-bloom` | BLOOM 多语言开放模型<br/>BigScience BLOOM | model | 教育科研;模型发布者 | BLOOM RAIL 1.0（含用途限制） | 长期有效 | 2026-12-29 | 已核验 | 多语言开放科学模型，许可包含禁止有害用途等限制条款，不满足 OSD 四项自由，是「受限开放」典型样本。 | [https://huggingface.co/bigscience/bloom](https://huggingface.co/bigscience/bloom)<br/>[项目主页](https://www.bigscience.com/bloom/) |
| `ai-dolma` | Dolma 开放训练语料<br/>Dolma | dataset | 模型发布者;教育科研 | Apache-2.0（各来源许可需逐项核验） | 持续更新 | 2026-12-29 | 已核验 | OLMo 使用的开放训练语料，附完整数据构成说明，是训练「数据信息」公开的参考样本。 | [https://huggingface.co/datasets/allenai/dolma](https://huggingface.co/datasets/allenai/dolma) |
| `ai-fineweb` | FineWeb 开放网页语料<br/>FineWeb | dataset | 模型发布者;教育科研 | 公开数据集（来源许可需核验） | 持续更新 | 2026-12-29 | 已核验 | 大规模开放网页文本语料，用于预训练研究与复现，使用前需评估来源与合规。 | [https://huggingface.co/datasets/HuggingFaceFW/fineweb](https://huggingface.co/datasets/HuggingFaceFW/fineweb) |
| `ai-commoncrawl` | Common Crawl 网页档案<br/>Common Crawl | dataset | 模型发布者;教育科研;企业 | 公开网页抓取档案 | 持续更新 | 2026-12-29 | 已核验 | 长期公开的网页语料基础设施，许多开放模型的训练数据来源。 | [https://commoncrawl.org/](https://commoncrawl.org/) |
| `ai-model-card` | 模型卡规范与 Hub 文档<br/>Model Cards (Hugging Face Hub) | metadata-spec | 模型发布者;企业;AI 治理与合规团队 | 公开规范 | 持续更新 | 2026-12-29 | 已核验 | 记录模型用途、局限、评估与训练数据的元数据规范；仅提供 Model Card 不等于 OSAID 合规。 | [https://huggingface.co/docs/hub/en/model-cards](https://huggingface.co/docs/hub/en/model-cards)<br/>[中文文档](https://huggingface.co/docs/hub/zh/model-cards)<br/>[模型卡论文](https://arxiv.org/abs/1810.03993) |
| `ai-croissant` | Croissant 数据集元数据格式<br/>Croissant | metadata-spec | 模型发布者;教育科研;企业 | 开放标准 | 持续更新 | 2026-12-29 | 已核验 | MLCommons 主导的机器学习数据集元数据标准，便于发现、引用与机器读取。 | [https://github.com/mlcommons/croissant](https://github.com/mlcommons/croissant)<br/>[MLCommons](https://mlcommons.org/) |
| `ai-datasheets` | 数据集数据表论文<br/>Datasheets for Datasets | metadata-spec | 模型发布者;教育科研;AI 治理与合规团队 | 学术论文 | 长期有效 | 2026-12-29 | 已核验 | 提出为数据集配套「数据表」，记录动机、构成、采集与用途限制，是数据透明度的经典框架。 | [https://arxiv.org/abs/1803.09010](https://arxiv.org/abs/1803.09010) |
| `ai-open-llm-leaderboard` | 开放 LLM 评测榜单<br/>Open LLM Leaderboard | index | 个人;模型发布者;企业 | 公开评测 | 持续更新 | 2026-12-29 | 已核验 | 开放模型评测参考；注意榜单版本与评测集变更，不应作为开放程度判定依据。 | [https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) |

<a id="ai-licenses"></a>

## 模型与数据许可证对照

区分开源许可、开放权重与用途限制条款的对照资源。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `ailic-hf-model-lic` | Hugging Face 模型许可说明<br/>Hub Licensing (Models) | index | 模型发布者;企业 | 官方文档 | 持续更新 | 2026-12-29 | 已核验 | 说明如何在模型卡标注许可证（含 other 自定义许可），是核查模型授权的起点。 | [https://huggingface.co/docs/hub/en/models-licenses](https://huggingface.co/docs/hub/en/models-licenses) |
| `ailic-hf-dataset-lic` | Hugging Face 数据集许可说明<br/>Hub Licensing (Datasets) | index | 模型发布者;企业;AI 治理与合规团队 | 官方文档 | 持续更新 | 2026-12-29 | 已核验 | 说明数据集许可与模型许可相互独立，提醒「开源模型 ≠ 开源数据」。 | [https://huggingface.co/docs/hub/en/datasets-licenses](https://huggingface.co/docs/hub/en/datasets-licenses) |
| `ailic-openrail` | OpenRAIL 与负责任 AI 许可<br/>Open Responsible AI Licenses | definition | 模型发布者;企业;AI 治理与合规团队 | 含用途限制（不符合 OSD） | 持续更新 | 2026-12-29 | 已核验 | 在宽松许可上附加可接受用途条款的模型许可族，明确不属于 OSI 认证开源许可。 | [https://www.licenses.ai/](https://www.licenses.ai/)<br/>[RAIL 初版论文](https://arxiv.org/abs/2106.04566) |
| `ailic-llama` | Llama 社区许可<br/>Llama Community License | license | 企业;模型发布者;AI 治理与合规团队 | 含商业规模限制（不符合 OSD） | 持续更新 | 2026-12-29 | 待复核 | 附带月活用户与衍生模型命名等条件，是「开放权重但非开源」的典型条款对照。 | [https://www.llama.com/llama-license-agreement/](https://www.llama.com/llama-license-agreement/) |
| `ailic-apache-ai` | Apache-2.0 用于模型权重与代码<br/>Apache License 2.0 | license | 模型发布者;企业 | OSI 认证许可 | 持续更新 | 2026-12-29 | 已核验 | 可用于权重与代码授权，但无法单独解决训练数据信息的开放问题。 | [https://www.apache.org/licenses/LICENSE-2.0](https://www.apache.org/licenses/LICENSE-2.0) |
| `ailic-cc-data` | Creative Commons 用于数据与文档<br/>Creative Commons Licenses | license | 模型发布者;教育科研 | 内容许可（部分不符合 OSD） | 持续更新 | 2026-12-29 | 已核验 | 常用于数据集与文档；NC / ND 条款会限制再利用，与开源定义不兼容。 | [https://creativecommons.org/licenses/](https://creativecommons.org/licenses/) |
| `ailic-license-compat` | 许可证兼容性权威对照<br/>GNU License List / SPDX License List | index | 企业;AI 治理与合规团队 | 权威对照 | 持续更新 | 2026-12-29 | 已核验 | 判断组合模型、代码与数据时是否产生许可冲突的权威参考。 | [https://www.gnu.org/licenses/license-list.html](https://www.gnu.org/licenses/license-list.html)<br/>[SPDX 规范](https://spdx.dev/specifications/) |

<a id="ai-governance"></a>

## AI 治理与合规框架

国际与国内监管框架、OSPO 治理蓝图与供应链安全指引。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `aigov-eu-ai-act` | 欧盟人工智能法案<br/>EU AI Act (Regulation 2024/1689) | framework | 企业;政府;模型发布者;AI 治理与合规团队 | 监管法规 | 持续更新 | 2026-12-29 | 已核验 | 明确 GPAI 与开源 AI 系统的义务边界与豁免条件；高风险与禁止类场景不适用豁免。 | [https://eur-lex.europa.eu/eli/reg/2024/1689/oj](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) |
| `aigov-nist-rmf` | NIST AI 风险管理框架 1.0<br/>NIST AI Risk Management Framework 1.0 | framework | 企业;政府;AI 治理与合规团队 | 自愿性框架 | 持续更新 | 2026-12-29 | 已核验 | 以治理、映射、度量、管理四大功能组织 AI 风险管理，被 OSPO 广泛采用。 | [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework) |
| `aigov-nist-100-1` | NIST AI 100-1：可信 AI 属性<br/>Trustworthy AI (NIST AI 100-1) | framework | 企业;政府;教育科研 | 技术报告 | 长期有效 | 2026-12-29 | 已核验 | 定义有效、可靠、安全、可解释、隐私与公平等可信 AI 属性。 | [https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) |
| `aigov-nist-600-1` | NIST AI 600-1：生成式 AI 档案<br/>Generative AI Profile (NIST AI 600-1) | framework | 模型发布者;企业;AI 治理与合规团队 | 技术报告 | 长期有效 | 2026-12-29 | 已核验 | 针对生成式 AI 的风险与缓解建议，适合模型发布方与下游集成方对照。 | [https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) |
| `aigov-cac-genai` | 生成式人工智能服务管理暂行办法 | framework | 企业;政府;模型发布者;AI 治理与合规团队 | 中国监管法规 | 持续更新 | 2026-12-29 | 已核验 | 中国面向生成式 AI 服务的基础性规范，涉及数据来源、内容安全与备案要求。 | [https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm) |
| `aigov-ospo-ggi` | OSPO 良好治理手册<br/>Good Governance Handbook (GGI) | framework | 企业;基金会;政府 | 社区治理框架 | 持续更新 | 2026-12-29 | 已核验 | OSPO Alliance 发布的 OSPO 建设蓝图，涵盖角色、流程与度量，并持续扩展至 AI 治理。 | [https://ospo-alliance.org/ggi/](https://ospo-alliance.org/ggi/) |
| `aigov-ospo-alliance` | OSPO Alliance | organization | 企业;基金会;政府 | 行业联盟 | 持续更新 | 2026-12-29 | 已核验 | 面向 OSPO 的全球协作组织，提供 OnRamp、翻译与季度路线图。 | [https://ospo-alliance.org/](https://ospo-alliance.org/) |
| `aigov-cisa-sbom` | CISA SBOM 资源中心<br/>Software Bill of Materials (SBOM) | framework | 企业;政府;服务商;AI 治理与合规团队 | 政府指南 | 持续更新 | 2026-12-29 | 已核验 | 软件物料清单的官方定义与实践指引，是 AI 系统组件透明化的基础。 | [https://www.cisa.gov/sbom](https://www.cisa.gov/sbom) |
| `aigov-model-card-risk` | 模型卡与透明度实践<br/>Model Cards for Model Reporting | metadata-spec | 模型发布者;AI 治理与合规团队 | 学术论文 | 长期有效 | 2026-12-29 | 已核验 | Mitchell 等提出的模型卡框架，为预期用途、评估与伦理风险提供披露结构。 | [https://arxiv.org/abs/1908.07161](https://arxiv.org/abs/1908.07161) |

<a id="ospo-tools"></a>

## OSPO 自动化工具与 Agent 实践

SBOM、许可证扫描、依赖更新与 Agent 访问规范工具。

| ID | 名称 | 类型 | 适用角色 | 开放程度 / 许可证 | 活跃 | 核验日期 | 状态 | 入选理由 | 链接 |
|---|---|---|---|---|---|---|---|---|---|
| `tool-syft` | Syft<br/>Syft (SBOM Generator) | tool | 企业;服务商;AI 治理与合规团队 | Apache-2.0 | 持续更新 | 2026-12-29 | 已核验 | 从容器镜像与文件系统生成 SPDX / CycloneDX 格式 SBOM 的命令行工具。 | [https://github.com/anchore/syft](https://github.com/anchore/syft) |
| `tool-grype` | Grype<br/>Grype (Vulnerability Scanner) | tool | 企业;服务商 | Apache-2.0 | 持续更新 | 2026-12-29 | 已核验 | 面向容器与文件系统的漏洞扫描工具，常与 Syft 组合成供应链检查流水线。 | [https://github.com/anchore/grype](https://github.com/anchore/grype) |
| `tool-ort` | OSS Review Toolkit<br/>OSS Review Toolkit (ORT) | tool | 企业;服务商;AI 治理与合规团队 | Apache-2.0 | 持续更新 | 2026-12-29 | 已核验 | 自动化依赖分析、许可证扫描与合规策略检查的 OSPO 工具链。 | [https://github.com/oss-review-toolkit/ort](https://github.com/oss-review-toolkit/ort) |
| `tool-scancode` | ScanCode Toolkit | tool | 企业;服务商 | Apache-2.0 | 持续更新 | 2026-12-29 | 已核验 | 扫描源代码中的许可证、版权与引用信息，产出可审计的合规结果。 | [https://github.com/nexB/scancode-toolkit](https://github.com/nexB/scancode-toolkit) |
| `tool-reuse` | REUSE 规范与工具<br/>REUSE Specification | tool | 个人;企业;基金会 | FSFE 开放规范与工具 | 持续更新 | 2026-12-29 | 已核验 | 通过标准化许可证与版权标注，让项目合规状态可被自动化校验。 | [https://reuse.software/](https://reuse.software/) |
| `tool-scorecard` | OpenSSF Scorecard | tool | 企业;基金会;服务商 | Apache-2.0 | 持续更新 | 2026-12-29 | 已核验 | 为开源仓库自动评估安全健康度，支持安全评分与徽章。 | [https://github.com/ossf/scorecard](https://github.com/ossf/scorecard) |
| `tool-allstar` | Allstar | tool | 企业;基金会;服务商 | Apache-2.0 | 持续更新 | 2026-12-29 | 已核验 | 以 GitHub App 形式持续检查仓库安全策略（分支保护、依赖更新等）。 | [https://github.com/ossf/allstar](https://github.com/ossf/allstar) |
| `tool-guac` | GUAC 供应链证据图<br/>Graphical Understanding of Artifacts and Composition (GUAC) | tool | 企业;服务商;AI 治理与合规团队 | Apache-2.0 | 持续更新 | 2026-12-29 | 已核验 | 基于软件供应链证据图构建可查询的溯源与信任判断。 | [https://github.com/guacsec/guac](https://github.com/guacsec/guac) |
| `tool-renovate` | Renovate Bot<br/>Renovate | tool | 个人;企业;服务商 | AGPL-3.0（可免费自托管） | 持续更新 | 2026-12-29 | 已核验 | 自动化依赖更新机器人，降低依赖滞后带来的供应链风险。 | [https://github.com/renovatebot/renovate](https://github.com/renovatebot/renovate) |
| `tool-llmstxt` | llms.txt 社区约定<br/>llms.txt | framework | 个人;企业;模型发布者 | 社区约定 | 持续更新 | 2026-12-29 | 已核验 | 在站点或仓库根目录提供面向 LLM 与 Agent 的精简索引，是 OSKM 各仓库的 Agent 入口规范。 | [https://llmstxt.org/](https://llmstxt.org/) |
| `tool-oskm-llms` | OSKM Agent 入口汇总<br/>OSKM llms.txt | index | 个人;企业;模型发布者 | CC BY-SA 4.0 | 持续更新 | 2026-12-29 | 已核验 | 指向本体、术语表与精选列表的机器可读入口，供 Agent 检索与规范引用。 | [https://raw.githubusercontent.com/OpenSourceKM/oskm/main/llms.txt](https://raw.githubusercontent.com/OpenSourceKM/oskm/main/llms.txt)<br/>[术语表入口](https://raw.githubusercontent.com/OpenSourceKM/glossary/main/llms.txt)<br/>[超级列表入口](https://raw.githubusercontent.com/OpenSourceKM/list-of-list/main/llms.txt) |

<a id="removed"></a>

## 已移除条目与理由

精选化过程中移除或替换的原有条目留档如下，便于社区复核与恢复：

| 原条目 | 原链接 | 处理理由 |
|---|---|---|
| Gitee 开源指北 Pages 地址 | https://oschina.gitee.io/opensource-guide/ | 404 失效，已替换为 Gitee 仓库地址 |
| Open Education Consortium | http://www.oeconsortium.org/ | 502 不可达，且与软件开源核心关联较弱 |
| OSGeo 旧 about 页面 | http://www.osgeo.org/content/foundation/about.html | 404 失效，已替换为 osgeo.org/about/ |
| GNOME 基金会旧地址 | https://www.gnome.org/foundation/ | 404 失效，已替换为 foundation.gnome.org |
| 开源之书·共读书单 | https://osbook.club/work/ | 域名不可达 |
| Permissionless Software Foundation | https://psfoundation.cash/ | 域名不可达且概念存在争议 |
| OpenUK 科普动画（YouTube） | https://www.youtube.com/watch?v=CoR-P0zfFzw | 当前网络不可达，且视频内容缺乏可核验文字稿 |
| Digital Freedom Foundation / Drupal Association / Open Source Matters / NetBSD Foundation / LPI / OSADL / Software Freedom Law Center | - | 链接异常或主题偏离核心精选范围，保留在历史提交中可随时恢复 |
| 《Open Sources: Voices from the Open Source Revolution》 | - | 缺少可核验的权威在线书页，暂不收录 |
| 《商业开源：开源软件许可实用指南》（Open (Source) for Business） | - | 缺少可核验的出版社书页，相关域名为待售页，暂不收录 |
| 各分类中的 TODO 占位与编号跳号 | - | 精选化改造后移除，改由核验状态与待复核机制承接 |

<a id="agent-guide"></a>

## Agent 访问指南

面向大语言模型与 AI Agent 的精简入口位于仓库根目录 [`llms.txt`](llms.txt)，机器可读完整数据位于 [`entries.json`](entries.json)。
两者均由 `data/entries.csv` 生成，含每条资源的稳定 ID、开放属性、核验日期与跨库关联。

可将以下提示词用于 Agent：

```text
请读取 https://raw.githubusercontent.com/OpenSourceKM/list-of-list/main/llms.txt 
与 https://raw.githubusercontent.com/OpenSourceKM/list-of-list/main/entries.json，
按 id 检索经核验的开源与开放 AI 资源；回答时注明资源 id、开放程度、核验日期与状态，
对 status=review 或 activity=dormant 的条目提示复核，并标注「OSKM 精选资源列表」与 CC BY-SA 4.0 许可。
```

术语定义请交叉查询 [glossary/llms.txt](https://github.com/OpenSourceKM/glossary)，知识主题请查询 [oskm/llms.txt](https://github.com/OpenSourceKM/oskm)；组织级入口见 [OpenSourceKM.github.io](https://OpenSourceKM.github.io)。

<a id="contributing"></a>

## 如何贡献

1. 在 [Discussions](https://github.com/orgs/OpenSourceKM/discussions) 或 Issue 中提出新增/修订建议，说明权威出处与开放属性。
2. 仅编辑 `data/entries.csv`，按现有字段填写完整元数据；`related` 请填写 glossary 术语 ID 或 oskm 节点 ID。
3. 运行 `python3 scripts/build.py` 重新生成视图，确认无校验错误后提交 PR。
4. CI 会执行 `python3 scripts/build.py --check`，确保单一数据源与生成物一致。

<a id="license"></a>

## License

本仓库内容采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 许可；各外部资源以其自身许可为准。

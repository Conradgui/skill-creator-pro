# Skill Creator Pro

> 为真实工作构建 Agent Skill，而不是制造形似 prompt 的演示品。

[English](./README.md) | 简体中文

Skill Creator Pro 是一套行为优先、面向 Codex 的新 Agent Skill 设计、构建、验证与发布工具。它基于
[OpenAI Skill Creator](https://github.com/openai/skills/tree/main/skills/.system/skill-creator)
进行扩展，加入明确的行为契约、可观察流程门槛、集合级架构、质量 lint、可移植性检查和真实前向测试。

**为什么这一层很重要：** Skill Creator 决定了用它构建的所有 Skill 的质量上限。

“Pro”表示由社区独立维护的工程化增强版，不代表 OpenAI 官方、付费或认可的版本。

## 它解决什么问题？

原版 Skill Creator 对 Skill 组成、渐进披露、配套资源、脚手架和结构验证提供了扎实的通用介绍。
真实生产工作则暴露出一些需要更明确工程契约的地方：

| 在基线版本中观察到的缺口 | 对真实 Skill 的风险 | Skill Creator Pro 的应对方式 |
|---|---|---|
| 从 Skill 内容和脚手架开始 | 文件夹即使很精致，也可能编码了错误行为 | 先确定触发分支、near miss、状态、副作用、证据和失败行为 |
| 调用主要通过元数据措辞描述 | Skill 可能漏触发、误触发，或复制错误 harness 的字段 | 把隐式/显式调用和 Codex policy 作为明确设计决定 |
| 资源指导集中在单个 Skill | Skill 集合会重复词汇、适配器和持久状态 | 为原语、编排器、工件、适配器和路由器分别指定唯一所有者 |
| 完成主要在整体流程层面描述 | Agent 可能草率跳过重要阶段，或在调查不足时停止 | 让重要步骤以可检查、必要时穷尽的 `Done when` 门槛结束 |
| 自动化主要做结构验证 | YAML 有效仍可能包含 TODO、弱指针、重复或平台陷阱 | 同时提供确定性结构检查和需要判断的质量 lint |
| 推荐前向测试，但没有固定最低覆盖 | happy-path 演示可能掩盖 trigger、权限和回归问题 | 在风险需要时覆盖触发、near miss、替代分支、输入受阻和历史回归 |
| 平台行为留给具体实现 | POSIX 假设、路径转换、编码或符号链接权限会伪装成 Skill 失败 | 把声明支持的运行时作为行为契约的一部分 |
| 没有端到端发布分支 | 本地有效的 Skill 仍可能带着过时身份、缺失署名、失败 CI 或未测试 installer 发布 | 把仓库打包和首次发布变成可观察工程门槛 |

目标不是让每个 Skill 都变大，而是让每个重要选择都有意识，让每个完成声明都能被观察。

## 边界：Skill Creator Pro 与 Skill Review

Skill Creator Pro 有意只负责**新 Skill 生命周期**。计划中的 `Skill Review` 负责**既有 Skill 生命周期**。

| 边界 | Skill Creator Pro | Skill Review |
|---|---|---|
| 起点 | 重复工作流、新能力，或有意在新身份下 fork/rebuild | 已存在并拥有真实使用、历史、测试和已观察失败的 Skill |
| 核心问题 | 这个新 Skill 应实现什么行为契约，又应如何发行？ | 这个既有 Skill 为什么这样运行，哪些设计可靠，哪些应改变？ |
| 核心产物 | 新的、经过验证与前向测试、可安装的 Skill 及其首次发行 | 有证据支撑的 review、架构模型，以及获授权后的改进补丁 |
| 默认修改方式 | 构建新的工件 | 先只读 review；只有获得明确授权才编辑 |
| 演化历史 | 仅在 rebuild 或 fork 时作为来源证据 | 区分已学习不变量与意外沉积的必需证据 |
| 发布归属 | 正在创建 Skill 的首次打包与发布 | 审计既有项目的 release drift；把 rebuild 或新发行契约交给 Creator Pro |

如果请求以“为什么这个既有 Skill 会误触发？”或“如何改进这个既有 Skill？”开始，应使用 Skill Review。
Creator Pro 可以修复自己在发布前循环中发现的缺陷，但这不会让它成为通用既有 Skill reviewer。

## 从 vibe prompting 到 Skill engineering

Matt Pocock 将其公开集合描述为自己用于“真正做工程，而不是 vibe coding”的 Skills，并强调这些 Skill
应当小型、易适配且可组合。参见
[`mattpocock/skills`](https://github.com/mattpocock/skills)。

Skill Creator Pro 把同一标准向上应用一层：应用到创建 Skill 的系统本身。一个可用于生产的 Skill 应当能回答：

- 它为什么对当前请求触发，又为什么应该拒绝一个 near miss？
- 哪些来源、状态和用户决定控制这次执行？
- 哪个可观察门槛把一个阶段与下一个阶段分开？
- 哪个工件能证明完成？
- 缺少证据、权限或运行时支持时会发生什么？
- 一个新 Agent 能否在没有隐藏提示的情况下复现预期流程？

## 塑造 Skill Creator Pro 的十二条原则

下表来自我们对 Matt Pocock 公开 Skills 的全仓研究。十二条的组织方式是我们的独立归纳，并不是由
Matt Pocock 创作或认可的官方列表。

| # | 原则 | 在本项目中的应用 |
|---|---|---|
| 1 | 以过程可预测性为目标 | 每次执行都遵循稳定的决策与验证路径 |
| 2 | 分离原语与编排 | 可复用纪律只有一个所有者，其他位置只做轻量组合 |
| 3 | 把 description 当作分支索引 | 每个真实调用分支只保留一个 trigger |
| 4 | 用领词压缩行为 | 使用 fail fast、single source of truth 等成熟概念 |
| 5 | 让重要步骤以可观察标准结束 | 可检查、必要时穷尽的 `Done when` 门槛 |
| 6 | 先设置便宜的 fail-fast 门槛 | 在委派前验证引用、输入、链接和权限 |
| 7 | 分开可查事实与用户决策 | Agent 检查环境，只向用户询问真正的选择或授权 |
| 8 | 用专用工件持久化状态 | 职责狭窄的 spec、ticket、ledger、report 和 handoff |
| 9 | 渐进披露分支专属上下文 | 带明确触发条件的条件参考 |
| 10 | 隔离彼此独立的判断轴 | 使用独立上下文并保留不同结果 |
| 11 | 提示正向行为，并设计负空间 | 命名目标行为，并处理重要的未写内容 |
| 12 | 持续剪枝 | 删除 no-op、重复、沉积和蔓延 |

完整解释、证据标签与来源链接见
[受 Matt Pocock 启发的 Skill 写作指南](https://github.com/Conradgui/matt-pocock-inspired-skill-writing)。

## 我们改了什么？

### 1. 先写行为契约，再写正文

每次重要任务都从具体案例开始，并记录：

- 结果；
- 触发分支与 near miss；
- 输入、状态、输出和副作用；
- 可观察的成功证据；
- 失败、退化与权限边界。

这可以防止一种常见失败：还没有决定 Skill 需要稳定什么行为，就已经开始写精致的 `SKILL.md`。

### 2. 调用方式与集合架构

Skill Creator Pro 使用 Codex 原生元数据来区分隐式与显式调用。在 Skill 集合层面，它把职责分配给：

- 可复用原语 Skill；
- 需要用户主动选择的编排器；
- 持久工件；
- provider 适配器；
- 面向人类的路由器；
- 推广与生命周期边界。

设计目标是每个行为或事实只有一个所有者，而不是创建一组彼此重叠的 prompt。

### 3. 带触发条件的信息层级

内容会被分类为主路径步骤、共享内联参考、条件参考、确定性脚本或输出 assets。只有某个分支需要的知识
会移到上下文指针之后，而该指针同时说明**何时**读取和**为什么**需要。

大型模块化 Skill 可以使用 capability manifest，把模块状态、trigger、reference、dependency、fallback
行为和 verifier 变成机器可检查合同。

### 4. 可观察控制流

流程会明确处理：

- 便宜的 fail-fast 前置条件；
- 固定来源发现顺序；
- 可检查且穷尽的完成标准；
- 停止与退化行为；
- 独立评估轴；
- 有边界的委派契约；
- 来源、修改、证据与审批的负空间。

有状态或高风险 Skill 还会把进度、证据结果、执行范围和可声明性分开。

### 5. 审查与编辑安全

当一个 Skill 既能判断又能修改工件时，Skill Creator Pro 会把它们视为不同模式。Review 默认只读。
Edit 模式先定义由主张、数字、引用、标识符或其他不变量组成的 immutable ledger，再对修改后输出进行验证。
当下游工件依赖审查结果时，finding ID 与 status token 会在 delta review 中保持稳定。

### 6. 更精简的脚手架

`init_skill.py` 现在创建最小的行为优先骨架：

```text
Outcome → consequential step → observable Done when → next step
```

只有明确请求时才创建可选 scripts、references 和 assets。示例文件是必须替换或删除的占位符，
不会成为永久教程沉积。

### 7. 更强的结构验证

`quick_validate.py` 检查的内容不止 frontmatter：

- Skill 与文件夹命名；
- 遗留 TODO；
- 500 行诊断边界；
- 实际本地 Markdown 链接和路径逃逸，并排除 fenced 示例；
- `agents/openai.yaml` 结构与 UI 元数据；
- `short_description` 长度；
- 显式调用 policy；
- default prompt 引用；
- 包括 `>-` 与 `|-` 在内的 YAML block scalar。

仓库回归测试固定覆盖 fenced code 处理、真实断链检测、YAML chomping marker 与 lint 隔离。

### 8. 面向判断的质量 lint

`quality_lint.py` 会暴露需要作者判断的风险：

- 模糊完成语言；
- 弱或缺失的上下文指针；
- 重复段落；
- 分散的否定指令；
- 缺失可观察完成标准；
- Windows 不安全的 Node `import.meta.url.pathname`；
- 英文与中文的指针及否定语言模式。

同类警告会被聚合，避免安全密集 Skill 用几十条相同信息淹没更重要的发现。

### 9. 按风险扩展的前向测试

对于复杂或曾经不可靠的 Skill，流程会覆盖：

- 一个应该触发的请求；
- 一个不应触发的 near miss；
- 常见 happy path；
- 一个显著不同的分支；
- 缺少输入或权限受阻路径；
- 已有故障 Skill 的原始回归。

新评估者只会收到原始工件和任务局部上下文，不会看到预期答案或计划中的修复。

### 10. 发布工程

当用户要求发布时，Creator Pro 会把发行视为 Skill 契约的一部分：

- 同步 Skill、文件夹、UI、仓库、router 与 installer 身份；
- 分开精确运行时工件、人类文档与测试 workbench；
- 保留上游许可证，并标记衍生文件修改；
- 运行时只使用一个事实源语言，人类翻译不得引入新规则；
- 运行结构、mechanics、behavior、documentation、license 与受支持平台 CI 门槛；
- 只有获得授权才创建远端，并等待远端 CI；
- 从公开远端重新 clone 和安装，确认只发现预期 Skill，并比较安装内容与来源身份；
- 当重命名衍生 Skill 必须与 upstream/system Skill 共存时，保留上游版本。

规范工作流见 [Skill Release Engineering](./skills/skill-creator-pro/references/release-engineering.md)。

## 来自持续迭代 Skill 的设计研究

在构建 Creator Pro 的过程中，我们把三个独立开发的 Skill 仓库作为设计研究对象。作者确认，这些架构来自
不断迭代，而不是一开始就完成了全部顶层设计。因此，演化过程而非偶发平台缺陷才是最有价值的证据。

| 仓库 | 逐步形成的架构 | 被显式化的质量控制 | Creator Pro 学到的内容 |
|---|---|---|---|
| [`immersive-motion-ui-skill`](https://github.com/Conradgui/immersive-motion-ui-skill) | Capability graph、Core/optional-Library 分层和 audit/redesign 模式 | 机器验证 manifest、显式 fallback、verifier 归属与证据状态 token | 当文字路由无法继续扩展时，大型模块 Skill 需要可检查 capability contract |
| [`project-verifier-skill`](https://github.com/Conradgui/project-verifier-skill) | 四阶段 control plane、authorization envelope 与分离状态维度 | 无副作用 preflight、绑定 source revision 的授权、receipt 与 claim eligibility | 高风险 Skill 不能把 progress、evidence outcome、execution scope 与可声明内容压缩到一个 status |
| [`Academic-Paper-Review-Skill`](https://github.com/Conradgui/Academic-Paper-Review-Skill) | Mode router、科学/文本判断轴、executor/evaluator 边界与格式 adapter | Immutable content ledger、稳定 finding ID、精确 status token、blind evaluation 与前向测试记录 | 同时判断和重写工件的 Skill 需要显式模式、受保护不变量与可追踪复查 |

共同结论是演化性的：复杂架构往往在真实失败暴露某个不变量后才出现。Creator Pro 因此支持增量构建与证据门槛；
未来 Skill Review 则负责先重建既有 Skill 的演化过程，再提出删除或重构建议。

Windows file-URL 转换、POSIX-first runner、UTF-8 边界和 symlink 权限仍是有用的次级证据，但不是架构主结论。
这些研究也反向修正了 Creator Pro：加入 YAML block scalar、聚合重复否定语言警告、识别中文指针，并从实际
链接 lint 中排除 fenced 示例。

架构、演化、命令、次级平台证据与限制见[真实仓库评估](./docs/REAL_WORLD_EVALUATION.zh.md)。

## 安装

### 方式 A：Agent Skills 安装器

```bash
npx skills@latest add Conradgui/skill-creator-pro
```

在提示中选择 `skill-creator-pro` 与 Codex。

### 方式 B：Codex Skill Installer

向 Codex 提出：

```text
Use $skill-installer to install the skill at
https://github.com/Conradgui/skill-creator-pro/tree/main/skills/skill-creator-pro
```

### 方式 C：手动复制

把 `skills/skill-creator-pro` 复制到 `$CODEX_HOME/skills/skill-creator-pro`；如果没有设置
`CODEX_HOME`，则复制到 `~/.codex/skills/skill-creator-pro`。

安装后重启 Codex 或开始新一轮对话，使新 Skill 被发现。

## 使用

创建新 Skill：

```text
Use $skill-creator-pro to turn this repeated workflow into a production-ready Codex skill.
```

打包并发布新 Skill：

```text
Use $skill-creator-pro to package the skill we just built as an installable public repository, run
the release gates, publish it, and verify remote installation.
```

有意把既有工作流重建为新的 Skill 身份：

```text
Use $skill-creator-pro to treat this existing workflow as source evidence for a new skill. Preserve
named invariants, define a new behavior contract, and release it under a non-conflicting identity.
```

对既有 Skill 进行原地审计或改进时，请使用计划中的 Skill Review。除非当前 Codex 配置覆盖该 policy，
Creator Pro 会对合适的新 Skill 创建与首次发行请求进行隐式调用。

## 仓库结构

```text
skill-creator-pro/
├── README.md
├── README.zh.md
├── LICENSE
├── NOTICE
├── docs/
│   ├── REAL_WORLD_EVALUATION.md
│   └── REAL_WORLD_EVALUATION.zh.md
├── tests/
│   └── test_validator_regressions.py
└── skills/
    └── skill-creator-pro/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── references/
        │   ├── openai_yaml.md
        │   ├── predictable-skill-design.md
        │   └── release-engineering.md
        └── scripts/
            ├── init_skill.py
            ├── generate_openai_yaml.py
            ├── quick_validate.py
            ├── quality_lint.py
            └── _yaml_subset.py
```

Skill 文件夹只包含运行时材料。面向人类的项目历史与评估报告保留在仓库根目录或 `docs/` 中。

## 兼容性

- 主要目标：Codex Skill 格式与 `agents/openai.yaml`。
- 运行时：Python 标准库，不依赖第三方 Python 包。
- 已测试发布门槛：Windows 与 Linux GitHub Actions。
- 其他兼容 Agent Skills 的 harness 可能可以加载 `SKILL.md`，但 Codex 专属调用与 UI 元数据必须翻译，
  不能假设可直接移植。

## 署名与独立性

Skill Creator Pro 是 OpenAI Apache-2.0 许可 Skill Creator 的衍生作品，包含大量独立修改。设计还受到
对 Matt Pocock 公开、MIT 许可 Skills 的全仓研究启发。OpenAI 与 Matt Pocock 均不维护或认可本项目。

准确来源版本与修改声明见 [NOTICE](./NOTICE)。

## 许可证

Apache License 2.0，见 [LICENSE](./LICENSE)。

# 真实仓库评估

[English](./REAL_WORLD_EVALUATION.md)

在构建 Skill Creator Pro 的过程中，我们把三个独立开发的公开 Skill 仓库作为设计研究对象：

1. [`Conradgui/immersive-motion-ui-skill`](https://github.com/Conradgui/immersive-motion-ui-skill)
2. [`Conradgui/project-verifier-skill`](https://github.com/Conradgui/project-verifier-skill)
3. [`Conradgui/Academic-Paper-Review-Skill`](https://github.com/Conradgui/Academic-Paper-Review-Skill)，
   其中包含 `paper-review` 与 `latex-paper-review`

测试没有修改源仓库。它们承担两个作用：暴露只有通过迭代才能看见的架构与质量控制模式，并用真实工件
校准 Creator Pro 工具。这样的研究用途不会让 Creator Pro 变成通用既有 Skill reviewer；该职责属于
计划中的 Skill Review。

作者确认，这些项目并不是一开始就设计好了所有机制。最强的结构来自反复实现、失败、审查和加固。
因此，主分析问题是：**迭代让哪个不变量变得显式？** 只有当平台问题改变 Skill 声称的行为时，
平台发现才会上升为主结论。

## 总览

| Skill 系统 | 通过迭代被显式化的架构 | 质量控制不变量 | Creator Pro 吸收的创建经验 |
|---|---|---|---|
| `immersive-motion-ui` | Capability graph、Core/optional-Library 分层、audit/redesign 模式 | 每个 capability 声明 fallback 与 verifier 归属；证据使用精确 outcome token | 只有当模块路由超出文字表达能力时，才引入机器可读 capability contract |
| `project-verifier` | 四阶段 control plane、authorization envelope、分离状态维度 | Preflight 无实时副作用；授权绑定 source revision 与关键限制；claim 取决于证据范围 | 高风险 Skill 应分别建模 progress、outcome、execution scope 与 claim eligibility |
| `paper-review` 与 `latex-paper-review` | Mode router、科学/文本判断轴、evaluator/executor 分离、格式 adapter | 编辑保护 immutable ledger；delta review 保留 ID；blind evaluation 检验迁移性 | 分开 review 与 mutation、保护不变量，并在复查中保留可追踪性 |

结构检查和平台发现仍然会被记录，但不会排在使 Skill 可靠的架构之前。

## 对 Skill Creator Pro 的校准修复

真实仓库首先暴露了评估器自身的三个问题。

### YAML block scalar

最初的子集解析器不接受 `>-` 与 `|-`，导致有效的 Project Verifier description 被错误解析。
解析器现在支持其受支持 YAML block scalar 子集中的 chomping marker。

### 聚合否定语言 lint

最初的 lint 每行产生一条警告。安全密集 Skill 会生成几十条近似结果，反而掩盖断链或元数据错误。
当前 lint 只生成一条聚合发现，并附代表性行号。

### 多语言上下文指针

最初的上下文指针启发式只识别 `for`、`when`、`read` 与 `see` 等英文词。现在它也识别 `详见`、`用于`
等中文条件以及编号流程链接。

这些修复很重要：质量工具必须区分陌生但有效的设计与真实缺陷。

## Immersive Motion UI

### 逐步形成的架构

- `capability-manifest.json` 让模块状态、trigger、reference、dependency、fallback 与 verifier
  契约可由机器检查。
- Core 与可选 Library 行为被分开：Library 扩展广度，但不是正常能力的隐式硬依赖。
- `PASS`、`PASS WITH FINDINGS`、`FAIL` 与 `NOT EXECUTED` 把执行证据与口头完成声明分开。
- `audit` 只读；`redesign` 在外科式修改前保护现有内容。

### 已执行证据

- Capability manifest validator：14 个 capability 记录全部通过。
- Data-UI 套件：15/15 通过。
- UI audit fixture：`PASS_WITH_FINDINGS`，包含一个 P2 pure-black/white 发现。
- Library query：返回 `LIBRARY_NOT_FOUND`，并正确退化为 Core-only 行为。

### 次级可移植性发现

16 个 Node 文件使用：

```js
new URL(..., import.meta.url).pathname
```

在 Windows 上，它可能生成 `/C:/...` 路径，随后被解析成重复盘符。可移植写法是：

```js
import { fileURLToPath } from "node:url";
const here = fileURLToPath(import.meta.url);
```

然后使用 `path.dirname` 与 `path.resolve` 推导本地路径。Skill Creator Pro 现在能在 Skill 内精确报告该模式。

## Project Verifier

### 逐步形成的架构

- 约 30 行的 `SKILL.md` 保留稳定合同，四个 workflow 文件承载阶段细节，是优秀的渐进披露设计。
- `phase_status`、`result_outcome`、`execution_scope` 与 `claim_eligibility` 相互独立，
  阶段完成不会被错误报告为正面结果。
- Profile、authorization envelope、receipt、source revision 与 limit 相互绑定；材料变化会使授权过期。
- Preflight 验证计划和边界，但不执行模型、API、scanner 或 target。

### 证据与平台边界

- Skill Creator Pro 结构验证：通过。
- 质量 lint：只有一条聚合的中文硬禁令审视信号；没有断链、弱指针或结构警告。
- 静态核心合同：10/10 通过。
- 大范围套件：Windows 环境中 105 项有 27 项成功执行；73 个 failure 与 5 个 error 主要来自缺少 `bash`，
  以及 `python3` 命中没有指向已安装解释器的 Microsoft Store alias。

这没有证明四阶段逻辑失败，而是证明维护测试工具偏向 POSIX。项目应明确声明 Bash 与 `python3` 为维护者运行时，
或通过 `sys.executable` 调用 Python，并提供支持 Windows 的 adapter。

## Academic Paper Review

### 逐步形成的架构

- Scientific Review 与 Text Quality Review 是不同轨道；polishing 不能覆盖科学判断。
- Mode router 分开 Default Review、Delta Review、Reference Audit 和 Authorial Polishing，
  默认模式不会悄悄扩大权限。
- Authorial Polishing 通过 immutable content ledger 保护主张、数据、公式、引用、符号和标签。
- Delta Review 保留 finding ID 和精确 status token，使历史审查可追踪。
- DOCX review 只覆盖可提取内容，外部检索采用 opt-in。

### 已执行证据

- `paper-review` 静态 Skill 合同：28/28 通过。
- 显式 UTF-8 模式下 proofing scanner：10/10 通过。
- 大范围套件：95 项中 92 项通过；剩余三项在隔离 Codex 与 blind-judge home 中创建认证符号链接时，
  触及 Windows 权限边界。

### 缺陷与建议

1. `paper-review/agents/openai.yaml` 的 `short_description` 为 65 字符，而 Codex 接受 25–64。
   有效替代为 `Evidence-led manuscript review and protected polishing`。
2. 中文 proofing 子进程使用 Windows 默认 code page。显式 UTF-8 后十项测试全部通过；子进程边界应指定 UTF-8。
3. Authentication symlink 需要 Windows Developer Mode 或提升权限。套件应给出精确原因后 skip，或使用另行评估、
   权限受限的 adapter，而不是默认复制凭据。
4. 337 行的 `paper-review/SKILL.md` 不是结构错误。任何披露重构前，都应通过真实调用 trace 判断哪些部分是
   全分支要求。

## 回灌到 Skill Creator Pro 的通用改进

1. 大型模块 Skill 可以使用 capability manifest 表达 status、trigger、reference、dependency、fallback
   与 verification。
2. 高风险流程应分开 progress、outcome、scope 和 claim eligibility，并把授权绑定到 source revision 与关键参数。
3. 同时支持 review 与 edit 的 Skill 应使用不同模式，修改前建立 immutable ledger，修改后验证 invariants。
4. 后续流程引用早期发现时，稳定 ID 与精确 status token 很重要。
5. 平台支持属于行为契约：使用 `fileURLToPath`、`sys.executable`、显式 UTF-8，以及已测试或已声明的
   symlink/Bash 假设。
6. 质量 lint 必须聚合重复信号，使可操作缺陷保持可见。

## 留给 Skill Review 的演化经验

这些设计研究同时界定了未来 Skill Review 与 Creator Pro 的不同工作：

1. 判断成熟快照前，先读取 changelog、project record、manifest、测试历史与 archived design。
2. 把 control plane、ledger、稳定 token 或 adapter 视为可能通过失败学到的护栏，并寻找使其必要的故障或需求。
3. 把不变量与沉积分开：重复指导、已被取代的 mode、过时 adapter，以及不再约束当前合同的测试。
4. 命名事实上已经存在的架构，但不要声称它从一开始就是顶层规划。
5. 按行为与质量影响排序：contract、ownership、state、gate、evidence、traceability 应排在偶发平台 mechanics 前。
6. 在用户授权改进补丁前保持只读；编辑后用促成变更的历史失败做回归。

Creator Pro 使用这些研究来创建更好的新 Skill。Skill Review 将使用其演化过程理解和改进既有 Skill。

## 发布工程案例：Skill Creator Pro

Creator Pro 自身的发布成为第一份完整 release-engineering fixture：

- 衍生 Skill 从 `skill-creator` 重命名为 `skill-creator-pro`，从而恢复 OpenAI bundled Skill 并让两种身份共存；
- 运行时文件隔离在 `skills/skill-creator-pro`，README、翻译、测试、评估证据、changelog 与贡献策略留在安装工件外；
- 保留 Apache-2.0、固定来源版本、标记修改文件，并用 `NOTICE` 分开代码衍生与方法论启发；
- 英文保持运行时事实源，中文文档镜像面向人类的结构；
- Windows 与 Linux CI 执行结构验证、严格 lint、回归测试、脚本编译与脚手架烟雾测试；
- Codex installer 与 `npx skills` 都从公开远端只发现一个 Skill；
- 来源、全局安装和 installer-local 副本通过哈希比较；
- 共存测试中发现的 fenced-code 误报在当前发行前成为回归测试。

规范运行时流程见
[Skill Release Engineering](../skills/skill-creator-pro/references/release-engineering.md)。

## 证据限制

- 没有运行需要真实账号、付费调用或外部生产服务的测试。
- 多个 Motion UI 根脚本因同一个 Windows file-URL 问题无法启动；核心行为通过可运行的独立 validator
  与 fixture 得到验证。
- Project Verifier 大范围测试结果是平台适配证据，不是 Linux/macOS 逻辑回归结果。
- Academic 的三个错误精确位于 Windows symlink 权限边界，没有被重新标记为 Skill 逻辑失败。

全文始终把结构验证、仓库测试和行为证据分开报告。

# 真实仓库评估

[English](./REAL_WORLD_EVALUATION.md)

Skill Creator Pro 作为审计与验证工具，对三个独立开发的公开 Skill 仓库进行了测试：

1. [`Conradgui/immersive-motion-ui-skill`](https://github.com/Conradgui/immersive-motion-ui-skill)
2. [`Conradgui/project-verifier-skill`](https://github.com/Conradgui/project-verifier-skill)
3. [`Conradgui/Academic-Paper-Review-Skill`](https://github.com/Conradgui/Academic-Paper-Review-Skill)，
   其中包含 `paper-review` 与 `latex-paper-review`

测试没有修改源仓库。这些仓库承担两个作用：评估 Skill，同时校准评估器。当一个有效 Skill 暴露出误报时，
我们先修复 Skill Creator Pro，再记录测试结果。

## 总览

| Skill | 结构验证 | 质量信号 | 仓库测试 | 主要结论 |
|---|---|---|---|---|
| `immersive-motion-ui` | 通过 | 聚合审视 27 条硬禁令；一个 Node 路径可移植风险 | Capability manifest 通过；data-ui 15/15 通过；Library fallback 通过 | 模块路由和 fallback 很强；Windows file-URL 转换是真实缺陷 |
| `project-verifier` | 通过 | 一条聚合的中文硬禁令信号 | 10/10 静态核心合同通过；大范围套件受运行时假设阻断 | 状态维度与授权较成熟；平台支持需要明确合同 |
| `paper-review` | 失败一项 | 聚合审视 34 条硬禁令；主文件 337 行 | 28/28 静态合同通过；UTF-8 下 proofing 10/10 | 一个 Codex UI 字符串超限一字符；模式与不变量设计很强 |
| `latex-paper-review` | 通过 | 聚合审视 12 条硬禁令 | 由同一 Academic 套件覆盖 | 专用触发和技术审查边界清晰 |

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

### 观察到的强设计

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

### 发现的缺陷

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

### 观察到的强设计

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

### 观察到的强设计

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

## 证据限制

- 没有运行需要真实账号、付费调用或外部生产服务的测试。
- 多个 Motion UI 根脚本因同一个 Windows file-URL 问题无法启动；核心行为通过可运行的独立 validator
  与 fixture 得到验证。
- Project Verifier 大范围测试结果是平台适配证据，不是 Linux/macOS 逻辑回归结果。
- Academic 的三个错误精确位于 Windows symlink 权限边界，没有被重新标记为 Skill 逻辑失败。

全文始终把结构验证、仓库测试和行为证据分开报告。

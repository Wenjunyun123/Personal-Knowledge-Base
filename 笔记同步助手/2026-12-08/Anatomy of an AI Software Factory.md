---
author: Akshay 🚀
source: X
url: https://x.com/akshay_pachaar/status/2129640314420052121?a=F2az22hRb84eTTE_FXU&s=19
saved: 2026-12-08 00:04:42
tags:
  - 笔记同步助手
id: a2e48248-49f8-4a54-9aae-5f8dc1ca9e58
---

<!-- notehelper:translation:start -->
**中文译文**（AI 翻译，仅供参考）

事实上，这是使用编程智能体并充分发挥其效能的实用指南。如今最重要的技能，是规模化运行编程智能体，同时确保它们产出的不是粗制滥造的东西。

如果你坚持读到最后，你大概率能比 99.9% 的人更熟练地使用编程智能体。

---

我们大多数人已经在使用一个编程智能体。你交给它一项任务，查看差异，然后决定是否保留，这样就够用了。

问题始于你打开第二个 Claude Code 会话，接着又打开第三个。在一个小时里，你会感觉自己的产出翻了三倍。

然后，其中两个智能体编辑了同一个文件，其中一个悄无声息地覆盖了另一个。每个会话都报告“已完成”，而你整个下午都在查看差异，试图弄清楚哪些报告是真的。

有些工程师早已远远越过了这道墙。SpaceX 的首席工程师 Lauren Tan（又名 potato）在 10 月将 3,127 个拉取请求发布到了生产环境。她的团队当月发布了约 11,000 个拉取请求，其中大约只有百分之零点五被回滚。

她并不会阅读 3,000 份差异。在那次演讲中，她对智能体所做的每一项修正都会变成一项确定性检查，而她的审查工作也缩减为只需查看这些检查生成的证据。

能够以这种规模交付的工程师和团队，使用的模型与你相同。他们拥有的是围绕智能体建立的一套流程。这套流程决定由谁负责什么，使用编写代码的智能体之外的工具检查工作，并在不良变更落地之前将其阻止。

这套流程就是一个 AI 软件工厂。于是，我搭建了一个，在小型演示应用上让真实工单贯穿其中运行，然后将其拆解开来。

本文介绍了 AI 软件工厂的八个组成部分，并完整跟踪一个工单从开始到结束的过程。最后，整个工厂会以一组纯文件的形式呈现为 Claude Code 插件，你可以阅读它、安装到自己的代码仓库中，并立即运行。

# 你将学到什么

读完本文后，你将知道如何：

-   将软件交付拆分为多个工位，每个工位由一个智能体负责，只完成一项工作，并且只使用所需的工具
-   使用 git worktree 同时运行多个工单，避免智能体相互干扰
-   让负责构建变更的智能体不参与评分，并让评分者自行收集证据
-   编写硬性规则，决定哪些变更必须由人工查看，从而只审查少数高风险变更，而不是每一份差异
-   安全地合并并行工作，每次合并一个分支，并在合并结果上运行测试
-   使用单命令检查、离线测试、截图命令以及可供遵循的 CLAUDE.md，为智能体准备好代码库
-   当工厂出现错误时，改进工厂本身

3 个工单并行运行的生命周期：

# 工厂实际上会做什么

在汽车工厂中，底盘从一端进入，经过一系列工位；每个工位每次都以相同方式完成一项工作。正是这一顺序让它成为工厂。

有三种理念让这一流程得以运转。

-   每个工位都有书面说明。Toyota 将其称为标准作业，意味着无论在哪个班次，任务都以相同方式完成。
-   每个工位都会检查自己的产出。缺陷会在发生的地方被发现，而不是等到后续工位才被发现——那时再返工的成本已经十分高昂。
-   任何人都可以停止生产线。Toyota 的安灯绳让任何工人都能暂停生产；当机器检测到故障时，也会自行停止。

此外，还有一个人从不制造汽车。流程工程师负责设计整条生产线，测量流程在哪些环节出现减速或产生缺陷，并调整工位来解决问题。

生产线才是能够长期保留的资产，因为更好的生产线会改善此后生产的每一辆汽车。

多年来，软件一直拥有这个工厂的一半能力。CI/CD 会在每次提交时，以相同方式构建、测试和部署代码，全程无需人工介入。

保持人工操作的那个工位是第一个——由人将一项任务转化为代码。编码代理将其自动化，而 AI 软件工厂则将这条生产线向上延伸，把它也纳入其中。

# 为什么现在有可能实现软件工厂

1968 年，General Electric 的 Bob Bemer 提出了“软件工厂”的概念。翌年，Hitachi 启用了其 Software Works，这是首座以工厂方式运营软件的设施。

这些工厂对工具和衡量标准进行了标准化，但编写代码仍然是一项需要手艺的工作，因此它们只能围绕执行工作的人来组织流程。

如今有两点发生了变化。编码代理如今可以完成程序员在工作中的那部分任务：读取代码、进行修改、运行测试并修复出现的问题。

工厂的其余部分也变得易于构建。在 Claude Code 中，每个工位都是一个普通文件：每个工人对应一个子代理，每项流程对应一项技能，每次自动检查对应一个钩子，而一个 git worktree 则为每个代理提供自己的代码副本。

这些文件保存在 git 中，并像其他代码一样不断改进，因此这座工厂最终会成为一套你可以阅读的东西。

团队已经采用这种方式开展工作。Stripe 的代理每周合并一千多个拉取请求，每个请求都由人工审核（Stripe）；Spotify 则报告有数百万次自动化维护改动被合并，其中大多数没有人工参与（Spotify）。

# 难点在于多个代理同时修改一个代码库

当多个代理同时处理同一个仓库时，困难便开始出现，并以三种形式显现。

1.  第一种是物理冲突。共享同一工作区的代理会同时编辑相同的文件，一个代理尚未完成的修改会导致另一个代理的测试运行失败，而且没人能判断究竟是谁的编辑引发了问题。
2.  第二种是逻辑冲突，即使每个代理都有自己的副本，这种冲突仍然存在。两个代理在各自的分支中修改同一个样式表，每项修改单独运行时都正常，但两者汇合时就会发生冲突。
3.  第三种最难察觉，即代理批准自己的工作。Anthropic 发现，被要求给自己的输出评分的代理总会称赞自己的成果；而一个被要求持怀疑态度的独立代理给出的评分要诚实得多（Anthropic）。

工厂用其中一个组成部分来解决每个问题。

-   隔离的工位用于应对物理冲突，
-   合并队列用于处理逻辑冲突，
-   独立的检查员用于处理自我评分。

# 工厂与循环和测试框架的关系

工厂构建在两层之上：代理循环和测试框架。

循环是编码代理的核心。模型调用工具、读取结果并决定下一步行动，直到任务完成。

测试框架通过工具、记忆、上下文和防护机制来包裹这一循环。Claude Code 是一种测试框架，而 `.claude/` 文件夹负责为项目配置它。

测试框架相当于一个工位上的一个工人。工厂则将许多工位连接成一条明确的流程，在它们之间设置检查，并记录所有经过的环节。

AI 软件工厂是一套定义明确且可重复执行的流程：接收一个请求，让由编码代理组成的各个工位在隔离的工作空间中处理该请求，独立于构建结果的代理对结果进行验证，安全地完成合并，并记录发生的事情，从而持续改进流程本身。

这一定义也排除了某些做法。让一个代理整夜循环，只是在持续运作一个工位；运行在云端的 Claude Code，只是位于其他地方的某个工位；而一群没有独立检查机制的代理团队，则缺少检查工位。

# AI 软件工厂的构成

AI 软件工厂由八个部分组成。每个部分都对应一条实体生产线上的一个工位，并且在 Claude Code 中都是一个普通文件。

如果按一个项目来规划，整座工厂只需要装在一个小型文件夹树中。

\`\`\`plaintext ai-software-factory/ ├── CLAUDE.md # project rules every agent reads ├── .claude/settings.json # permissions, worktree base ├── plugins/factory/ # the factory, as a Claude Code plugin │ ├── agents/ │ │ ├── spec-writer.md # writes the work order │ │ ├── builder.md # runs in its own worktree │ │ ├── evaluator.md # read-only inspector │ │ └── approver.md # merges or escalates │ ├── skills/ │ │ ├── run/SKILL.md # the line supervisor, /factory:run │ │ ├── init/SKILL.md # sets the factory up in your repo │ │ └── board, approve, reject, add │ ├── hooks/ │ │ ├── hooks.json # wires the two hooks below │ │ ├── check-edit.sh # runs after every edit │ │ └── builder-gate.sh # runs when a builder tries to finish │ ├── bin/factory # puts the CLI on Claude's PATH │ └── scripts/ │ ├── cli.ts # the deterministic steps │ └── listen-issues.sh # GitHub issue intake └── factory/ ├── config.json # commands, edit checks, escalation rules ├── tickets/ # the ledger, one file per ticket ├── specs/ # work orders ├── runs/ # run records and costs ├── evidence/ # evaluator screenshots └── kaizen.md # improvements to the factory itself \`\`\`

工厂本身以 Claude Code 插件的形式发布，每个项目只在 `factory/` 中保存自己的状态。这种拆分方式让你可以重置账本而不影响工厂，也可以修改工厂而不丢失其历史。

一个技能 `/factory:run` 充当流水线主管。它将每个工单从一个工位移动到另一个工位，尽可能并行启动智能体，并且从不亲自编写产品代码。

1\. 入口，工作进入流水线的地方

工单是 `factory/tickets/` 中的 Markdown 文件，可以手动编写，也可以从带有 `factory` 标签的 GitHub issue 创建。无需任何人输入提示词，工作就能进入流水线。

2\. 账本，一块共享的进度看板

每个工单文件都携带一个状态，从 `ready` 逐步变为 `merged`，就像看板中的一张卡片。只有主管会更新它，因此并行运行的智能体不会争抢看板。

3\. 工单规范，在编写任何代码之前写成的规格说明

规格编写智能体会将每个工单转化为三到六条验收标准，每条标准都会指明用于证明其达标的测试或截图。如果工单含义不明确，它会标记给某个人处理，而不是自行猜测。

4\. 隔离的工位，每个智能体使用一个检出目录

每个构建者都在自己的 git worktree 中工作，也就是位于独立分支上的单独文件夹，因此两个构建者可以编辑同一个文件，而不会看到对方尚未完成的工作。构建者定义中的一行配置即可完成这一设置。

\`\`\`markdown --- name: builder description: Implements exactly one factory ticket from its spec inside its own git worktree... isolation: worktree tools: Read, Edit, Write, Bash, Glob, Grep model: sonnet --- \`\`\`

5\. 构建者，每个工单都开启一个全新会话

构建者实现一份规范，为其验收标准添加测试，运行检查并提交代码。返工会交给一个新的构建者会话，该会话通过 git 获取之前的成果，并在提示词中接收检查员的反馈。

6\. 独立检查，构建者绝不评判自己的工作

一个独立的评估智能体负责重新运行测试、对运行中的应用截图，并依据自身证据逐条检查验收标准。它没有编辑工具，因此只能报告问题，绝不会擅自悄悄修复。

7\. 关卡，流水线上的紧急停止绳和合并队列

两个钩子充当andon 绳（一种拉下后即可停止生产线的插头）。`check-edit.sh` 会在每次编辑后运行快速类型检查；首次运行时，它发现了一个构建者导入了两个尚未编写的函数。`builder-gate.sh` 会在检查失败或工作尚未提交时阻止构建者结束任务，并设置了上限，防止无限循环。

检查完成后，审批智能体会决定变更是否自行合并，还是交由某个人处理。架构模式变更、工厂自身的配置以及依赖项编辑始终交由某个人处理。

获批的更改会进入合并队列，该队列每次合并一个分支，并在提交前对合并后的代码重新运行检查。这类步骤绝不应有所变动，因此它们被置于一个脚本中，即 factory CLI；你也可以通过 `npm run factory --` 在 shell 中运行它。

因此，factory 中确定性的部分仍然是确定性的，并且不依赖 LLM。

8\. 对生产线本身的测量与改进

每个工单都会在 `factory/runs/` 中留下一条运行记录，其中包含计时、构建轮次、评估器的判定以及结果。factory 本身的问题会记录到 `factory/kaizen.md` 中，而修正某个 agent 的指令，能够改进之后的每一个工单。

当所有部分都已就位时，要最清楚地看到它们如何协同工作，最清晰的方式就是跟随一个真实工单走完整条生产线。

# 跟随一个工单走完整条生产线

这是 factory 首次在 paper tracker（仓库中的演示应用）上运行时处理的一个真实工单。我有意保持该应用简单，以便你把注意力放在理解 factory 的工作方式上，而不是应用本身的工作方式。

工单 T-002 要求添加一个搜索框，在输入时缩小列表范围。

1\. 该工单是 `factory/tickets/` 下的一个 Markdown 文件，可以手动编写，也可以由 listener 根据带有 `factory` 标签的 GitHub issue 创建。本次运行从 `/factory:run 3` 开始，它选取了 T-002 和另外两个工单。

\`\`\`markdown --- id: T-002 title: 按标题或作者搜索论文 status: ready priority: 2 ---

\## 请求

在列表上方添加一个搜索框，在输入时筛选论文，匹配标题或作者，且不区分大小写。 \`\`\`

2\. spec writer 会读取工单、`CLAUDE.md` 和代码，然后编写 `factory/specs/T-002.md`。它的六项标准中有两项各自附带检查：

\`\`\`markdown 2. Typing \`dao\` shows exactly 3 papers. Mamba matches only through its authors, "Gu and Dao". (check: e2e test) 6. At 1280px and 390px wide, in light and dark, the search box shows above the list and has a focus ring when reached with Tab. (check: screenshot) \`\`\`

3\. builder 在另外两个 builder 旁边的独立 worktree 中工作。它添加了搜索框、筛选功能和空状态，编写了五个 Playwright 测试，运行检查并提交。其报告最后概述了它完成的工作：

\`\`\`markdown TICKET: T-002 TESTS: e2e/search.spec.ts (5 tests covering criteria 1-5) | check: pass | e2e: pass (35/35) NOTES: Criterion 6 (screenshots) was only partly checked. \[...\] I did not check the Tab focus ring by eye. \`\`\`

下面是它所做的更改，之前与之后如下。

4\. evaluator 不看报告。它在 builder 的 worktree 中重新运行了两个测试套件，截取了四张屏幕截图，并编写了自己的脚本，通过 Tab 键切换到搜索框，从而弥补了 builder 留下的缺口。

\`\`\`json { "ticket": "T-002", "verdict": "PASS", "checks": { "check": "pass", "e2e": "pass" }, "criteria": \[ { "n": 6, "met": true, "evidence": "Pressing Tab reaches the box at both widths and in both themes, with computed outline '2px solid' in the --focus color." } \] } \`\`\`

5\. approver 会运行升级检查。八个文件和 171 行更改没有触发任何硬性规则，因此它会阅读 diff 并作出决定。

\`\`\`json { "ticket": "T-002", "decision": "MERGE", "reason": "The escalation check passed and the change is a client-only search box that stays within the spec, with no changes to stored data, security or the server." } \`\`\`

6\. T-011 几分钟前刚刚合并，因此合并队列在提交前对合并后的代码重新运行了检查。

\`\`\`plaintext $ npm run factory -- merge T-002 worktree-agent-ad561de7bc404e381 {"id":"T-002","result":"merged","branch":"worktree-agent-ad561de7bc404e381"} \`\`\`

每个步骤都记录在 `factory/runs/T-002.json` 中。从 spec 到合并共用了九分钟，以下就是最终合并到 main 的内容。

# 并行处理两个工单

你也可以并行运行多个工单，而这正是 factory 的设计初衷。

在本示例中，我同时运行了两个工单：一个用于添加我们之前看到的搜索框，另一个用于添加深色模式切换开关。

两个工单完成后，工厂在 GitHub 上创建了一个合并后的 PR。你可以审查该 PR 中的所有更改。效果如下。

它还通过屏幕截图展示了添加该功能前后应用的并排对比：

## 将工厂引入你自己的项目

工厂并不与演示应用绑定。智能体、技能、钩子和 CLI 都位于插件中，而你的仓库只保留自己的配置、工单和运行记录。

最简单的做法是使用以下提示词。只需将其交给你的编程智能体，它就会为智能体当前运行所在的项目设置好工厂：

\`\`\`plaintext 在此仓库中从 https://github.com/patchy631/ai-software-factory 设置 AI 软件工厂。

1\. 阅读该仓库的 README，尤其是“将工厂引入你自己的代码库”。2. 根据其就绪清单检查此项目：Node 22.18+、jq、干净且状态良好的默认分支，以及分别用于设置、检查（lint 或类型检查加上单元测试，约一分钟）、e2e 和截图的命令。如果某项不适用，请使用 \`true\` 作为 e2e 或截图。运行每条命令。告诉我哪些检查通过、哪些内容缺失或不稳定，并提出修复方案。未经我同意，不要更改产品代码。3. 如果没有 CLAUDE.md，请起草一份，其中包含技术栈、命令、目录结构和约定，并在保存前展示给我。4. 在项目范围内安装插件：claude plugin marketplace add patchy631/ai-software-factory --scope project claude plugin install factory@ai-software-factory --scope project 5. 准备我在 /factory:init 中所需的答案：- 四条命令 - 必须始终由人工审查的路径：auth、billing、infra、CI 配置、依赖清单、迁移、.claude/ 和 factory/ - 建议的 maxDiffLines - 从此代码库的真实缺口 中提取 3 到 5 个小型初始工单，每个工单都要有明确的验收标准 6. 停止。不要提交任何内容。让我重启 Claude Code 并运行 /factory:init，同时提供你在步骤 5 中记录的备注，供我在那里使用。\`\`\`

## 使用插件

现在 let's 看看如何将其作为插件使用。首先，在 paper tracker 上试用一下，需要四条命令。

\`\`\`bash git clone https://github.com/patchy631/ai-software-factory.git ai-software-factory && cd ai-software-factory npm ci && npx playwright install chromium npm run check && npm run e2e claude --plugin-dir plugins/factory \`\`\`

在 Claude Code 中，/factory:board 会列出工单，/factory:run 1 会启动其中一个工单。

在自己的仓库中安装它只需从仓库根目录运行两条命令，随后插件会自行适配你的项目：

\`\`\`bash claude plugin marketplace add patchy631/ai-software-factory --scope project claude plugin install factory@ai-software-factory --scope project # then, inside Claude Code /factory:init \`\`\`

/factory:init 会查找你的安装、检查、端到端测试和截图命令，并运行每条命令以确认其正常工作。它会将这些命令以及构建人员需要的权限和始终需要交给人工审查的路径（如迁移、auth 和 CI 配置）写入 factory/config.json，并在写入任何内容前询问一次。

唯一硬性要求是必须有一条检查命令，用于运行类型检查和测试，并且在全新检出的代码中能够通过，因为每个工位都会依据它进行验证。

有一个设置步骤很容易被忽略。无头运行（包括 GitHub issue 监听器）会忽略项目的 .claude/settings.json，直到在交互式 Claude Code 会话中信任过该文件夹一次。

每个工位都会使用你的 Claude 套餐，并共享其用量限制，而仅一个工单就意味着至少四个智能体会话。较好的起点是对一个规模小且定义清晰的工单运行 /factory:run 1，只有当你能及时审查需要升级处理的事项时，才逐步增加并行构建人员。

制造业将这种节奏称为“按需求生产”，而如果工厂的产出速度超过审核人员的审核速度，只会积压一批无人审核的变更。

README 介绍了其余内容，包括如何让仓库准备就绪、每个配置项、一个 Python 示例以及如何自定义插件。

# 核心要点

AI 软件工厂并不是更聪明的智能体。它是一个围绕普通智能体构建的流程，包含各个工位、独立的检查机制、停止机制，以及所有经过该流程的内容记录。围绕智能体进行的验证，正是其输出值得信赖的原因。

这一设计由四个理念支撑。

-   在任何人开始构建之前先定义完成标准。每个工位都依据规范进行评估，并使用可验证的标准。
-   为每个构建者配备独立的工位。每个智能体使用一个工作树，每次只合并一项变更，从而避免并行工作相互冲突。
-   绝不让构建者评判自己的工作。只读评估器负责收集证据，并通过硬性规则决定哪些内容必须由人查看。
-   记录每次运行并改进流水线。修正智能体指令中的一次问题，能够改进此后的每一张任务单。

请将仓库视为模板，而不是需要直接复制的东西。仓库中的四个工位只是一个可实际运行的示例，你也可以添加安全审查工位、性能检查、迁移技能，或一个了解你的设计系统的智能体。每个新增工位都可以是插件中的另一个普通文件，或是 `factory/config.json` 中的另一个条目。

流水线本身也会不断改进。升级处理、检查失败和拒绝都会在 `factory/runs/` 和 `factory/kaizen.md` 中留下记录；修复流水线中的问题，会让之后的每次运行变得更好，因此质量能够与产出同步提升。

让它处理你能够明确描述的工作，并始终安排人员负责处理需要升级处理的事项。工程师的工作将从编写每一项变更，转向设计负责编写这些变更的流水线。

工厂、纸质任务跟踪器及其任务队列都在仓库中开源，README 涵盖了安装、配置和自定义。它可以在你现有的 Claude 套餐上运行，因此只需让一张任务单经过流水线，就足以看到它发挥作用；下一步则是设计属于你自己的流水线。

---

感谢阅读。

再见！ :)

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/cf_aa930ee6-bf80-4123-8ea4-28e61632ed62?u=https%3A%2F%2Fx.com%2Fakshay_pachaar%2Fstatus%2F2129640314420052121)
<!-- notehelper:translation:end -->

---

**English original**

![[笔记同步助手/images/a590fef1ea71f8680a8110435e2ca4da_MD5.jpg|cover]]

The de facto guide to using coding agents and getting more out of 'em. The most important skill to learn right now is running coding agents at scale while making sure they produce work that isn't slop.

If you stick around to the end of this article, you'll probably be able to use coding agents better than 99.9% of people.

---

Most of us already use one coding agent. You give it a task, read the diff and decide whether to keep it, and that works fine.

The trouble starts when you open a second Claude Code session, then a third. For an hour it feels like you tripled your output.

Then two of them edit the same file and one quietly overwrites the other. Every session reports "done", and you spend the afternoon reading diffs to find out which of those claims are true.

Some engineers are already far past that wall. Lauren Tan (aka potato), a principal engineer at SpaceX, shipped 3,127 pull requests to production in October. Her team shipped about 11,000 that month, and roughly half a percent of them were reverted.

![[笔记同步助手/images/8431c93b9f310421b28393a7aba96e7f_MD5.jpg]]

She doesn't read 3,000 diffs. In the talk, every correction she makes to an agent becomes a deterministic check, and her review has shrunk to looking at the evidence those checks produce.

Engineers and teams shipping at this scale use the same models you do. What they have is a process around the agents. It decides who works on what, checks the work with something other than the agent that wrote it, and stops a bad change before it lands.

That process is an AI software factory. So I built one, ran real tickets through it on a small demo app, and took it apart.

This article covers the eight parts of an AI software factory and follows one ticket from start to finish. It ends with the whole factory as a Claude Code plugin of plain files, which you can read, install in your own repo and run today.

# What you will learn

By the end of this article, you will know how to:

-   split software delivery into stations, each run by an agent with one job and only the tools it needs
-   run several tickets at once without agents stepping on each other, using git worktrees
-   keep the agent that builds a change from grading it, and make the grader collect its own evidence
-   write hard rules that decide which changes a person must see, so you review the risky few instead of every diff
-   merge parallel work safely, one branch at a time, with tests run on the merged result
-   prepare a codebase for agents with one-command checks, offline tests, a screenshot command and a CLAUDE.md they can follow
-   improve the factory itself when it gets something wrong

Lifecycle of 3 tickets running in parallel:

# What a factory actually does

In a car plant, a chassis enters at one end and moves through a series of stations, each doing one job the same way every time. That sequence is what makes it a factory.

![[笔记同步助手/images/d9b1740a20558631f342394dd00b209d_MD5.png]]

Three ideas make that sequence work.

-   Each station has written instructions. Toyota calls this standard work, and it means the task gets done the same way on every shift.
-   Each station checks its own output. A defect gets caught where it happens, instead of stations later when it is expensive to undo.
-   Anyone can stop the line. Toyota's andon cord lets any worker halt production, and its machines stop themselves when they detect a fault.

There is also a person who never builds a car. The process engineer designs the line itself, measures where it slows down or produces defects, and changes the stations to fix that.

The line is the asset that lasts, because a better line improves every car built after the change.

Software has always had half of this factory for years. CI/CD builds, tests and deploys your code the same way on every commit, with no human involved.

The station that stayed manual was the first one, a person turning a task into code. Coding agents automate it, and an AI software factory extends the line upstream to include it.

![[笔记同步助手/images/b5a57941b86c552f967d517232e0af75_MD5.png]]

# Why a software factory is possible now

Bob Bemer at General Electric proposed a "software factory" in 1968, and Hitachi opened its Software Works the following year as the first facility run as a factory for software.

Those factories standardized tools and measurement, but writing the code was still craft, so they could only organize the work around the person doing it.

Two things are different today. A coding agent can now do the programmer's part of the job, reading the code, making the change, running the tests and fixing what breaks.

The rest of the factory has also become easy to build. In Claude Code, every station is a plain file, with a subagent for each worker, a skill for each procedure, a hook for each automatic check, and a git worktree giving each agent its own copy of the code.

Those files live in git and get improved like any other code, so the factory becomes something you can read.

Teams already work this way. Stripe's agents produce more than a thousand merged pull requests a week, each reviewed by a human (Stripe), and Spotify reports millions of automated maintenance changes merged, most without a human in the loop (Spotify).

![[笔记同步助手/images/1f8f3b29be2599d46461bc538d2832b3_MD5.png]]

# The hard part is many agents changing one codebase

The difficulty starts when several agents work on the same repository at once, and it shows up in three ways.

1.  The first is physical collisions. Agents sharing one checkout edit the same files at once, one agent's half-finished change breaks another's test run, and nobody can tell whose edit caused what.
2.  The second is logical collisions, which survive even when each agent has its own copy. Two agents change the same stylesheet in separate branches, each change works alone, and the two conflict when they meet.
3.  The third is the hardest to see, an agent approving its own work. Anthropic found that agents asked to grade their own output reliably praise it, and that a separate agent told to be skeptical gives far more honest grades (Anthropic).

![[笔记同步助手/images/0e1c95963c84f42668ca7e1104d8bd25_MD5.png]]

A factory answers each problem with one part.

-   isolated stations handle physical collisions,
-   a merge queue handles logical ones,
-   and an independent inspector handles self-grading.

# Where a factory sits next to loops and harnesses

A factory sits on top of two layers, the agent loop and the harness.

The loop is the core of a coding agent. The model calls a tool, reads the result and decides the next step, until the task is done.

The harness wraps that loop with tools, memory, context and guardrails. Claude Code is a harness, and the .claude/ folder configures it for a project.

A harness is one worker at one workstation. A factory joins many workstations into a defined process, with checks between them and a record of everything that passed through.

![[笔记同步助手/images/ea8b3dafdf7d5a77b3088f751e9048be_MD5.png]]

An AI software factory is a defined, repeatable process that takes a request, runs it through stations staffed by coding agents in isolated workspaces, verifies the result independently of the agent that built it, merges it safely, and records what happened so the process itself can be improved.

The definition also rules things out. An agent looping overnight is one station working continuously, Claude Code in the cloud is a workstation somewhere else, and a team of agents with no independent checks is missing the inspection station.

![[笔记同步助手/images/7eeafd68ff93f87b1522c75cb4e73a31_MD5.png]]

# Anatomy of an AI software factory

An AI software factory has eight parts. Each one maps to a station on a physical line, and each one is a plain file in Claude Code.

![[笔记同步助手/images/c31ebffb5725eaac39ac8a0927466f60_MD5.png]]

Laid out as a project, the whole factory fits in one small folder tree.

\`\`\`plaintext ai-software-factory/ ├── CLAUDE.md # project rules every agent reads ├── .claude/settings.json # permissions, worktree base ├── plugins/factory/ # the factory, as a Claude Code plugin │ ├── agents/ │ │ ├── spec-writer.md # writes the work order │ │ ├── builder.md # runs in its own worktree │ │ ├── evaluator.md # read-only inspector │ │ └── approver.md # merges or escalates │ ├── skills/ │ │ ├── run/SKILL.md # the line supervisor, /factory:run │ │ ├── init/SKILL.md # sets the factory up in your repo │ │ └── board, approve, reject, add │ ├── hooks/ │ │ ├── hooks.json # wires the two hooks below │ │ ├── check-edit.sh # runs after every edit │ │ └── builder-gate.sh # runs when a builder tries to finish │ ├── bin/factory # puts the CLI on Claude's PATH │ └── scripts/ │ ├── cli.ts # the deterministic steps │ └── listen-issues.sh # GitHub issue intake └── factory/ ├── config.json # commands, edit checks, escalation rules ├── tickets/ # the ledger, one file per ticket ├── specs/ # work orders ├── runs/ # run records and costs ├── evidence/ # evaluator screenshots └── kaizen.md # improvements to the factory itself \`\`\`

The factory itself ships as a Claude Code plugin, and each project keeps only its own state in factory/. That split lets you reset the ledger without touching the factory, or change the factory without losing its history.

One skill, /factory:run, acts as the line supervisor. It moves each ticket from station to station, launches agents in parallel where it can, and never writes product code itself.

1\. Intake, where work enters

A ticket is a Markdown file in factory/tickets/, written by hand or created from a GitHub issue labeled factory. Work enters the line without anyone typing a prompt.

2\. The ledger, a shared board of what is in progress

Each ticket file carries a status that moves from ready to merged, like a card on a kanban board. Only the supervisor updates it, so parallel agents never fight over the board.

3\. The work order, a spec written before any code

The spec-writer agent turns each ticket into three to six acceptance criteria, each naming the test or screenshot that will prove it. If the ticket is ambiguous, it flags a person instead of guessing.

4\. Isolated stations, one checkout per agent

Each builder works in its own git worktree, a separate folder on its own branch, so two builders can edit the same file without seeing each other's half-finished work. One line in the builder's definition sets this up.

\`\`\`markdown --- name: builder description: Implements exactly one factory ticket from its spec inside its own git worktree... isolation: worktree tools: Read, Edit, Write, Bash, Glob, Grep model: sonnet --- \`\`\`

5\. Builders, one ticket per fresh session

A builder implements one spec, adds tests for its criteria, runs the checks and commits. Rework goes to a new builder session, which gets the earlier work through git and the inspector's feedback in its prompt.

6\. Independent inspection, where the builder never grades its own work

A separate evaluator agent, which never saw the build, reruns the tests, screenshots the running app and checks each criterion against its own evidence. It has no edit tools, so it can report a problem but never quietly fix it.

7\. Gates, the stop cord and the merge queue

Two hooks act as the andon cord (a plug, when pulled stops the production line). check-edit.sh runs a fast type check after every edit, and in the first run it caught a builder importing two functions it had not written yet. builder-gate.sh stops a builder from finishing while checks fail or work is uncommitted, with a cap so it cannot loop forever.

After inspection, the approver agent decides whether a change merges on its own or goes to a person. Schema changes, the factory's own configuration and dependency edits always go to a person.

![[笔记同步助手/images/c374f8b0295f490f98829a47ba51058e_MD5.png]]

Approved changes go through a merge queue that merges one branch at a time and reruns the checks on the combined code before committing. Steps like this should never vary, so they live in a script, the factory CLI, which you can also run from your shell with npm run factory --.

So, the deterministic part of the factory remains deterministic and does not depend on an LLM.

8\. Measurement and improvement of the line itself

Every ticket leaves a run record in factory/runs/ with its timing, build rounds, evaluator verdicts and outcome. Problems with the factory itself go into factory/kaizen.md, and fixing an agent's instructions improves every ticket that follows.

With every part in place, the clearest way to see them work together is to follow one real ticket through the line.

# Following one ticket through the line

This is one real ticket from the factory's first run on the paper tracker, the demo app in the repo. I’ve deliberately kept the app simple so you can focus on understanding how the factory works rather than how the app works.

Ticket T-002 asks for a search box that narrows the list as you type.

![[笔记同步助手/images/0ab8e650591368b3b09f4e58b9a0dd1e_MD5.png]]

1\. The ticket is a Markdown file in factory/tickets/, written by hand or created by the listener from a GitHub issue labeled factory. This run started with /factory:run 3, which picked T-002 and two other tickets.

\`\`\`markdown --- id: T-002 title: Search papers by title or author status: ready priority: 2 ---

\## Request

Add a search box above the list that filters papers as you type, matching the title or the authors, case-insensitive. \`\`\`

2\. The spec writer reads the ticket, CLAUDE.md and the code, then writes factory/specs/T-002.md. Two of its six criteria, each with its check:

\`\`\`markdown 2. Typing \`dao\` shows exactly 3 papers. Mamba matches only through its authors, "Gu and Dao". (check: e2e test) 6. At 1280px and 390px wide, in light and dark, the search box shows above the list and has a focus ring when reached with Tab. (check: screenshot) \`\`\`

3\. The builder works in its own worktree beside the other two builders. It added the search box, filtering and an empty state, wrote five Playwright tests, ran the checks and committed. Its report ends with what it did:

\`\`\`markdown TICKET: T-002 TESTS: e2e/search.spec.ts (5 tests covering criteria 1-5) | check: pass | e2e: pass (35/35) NOTES: Criterion 6 (screenshots) was only partly checked. \[...\] I did not check the Tab focus ring by eye. \`\`\`

Here is the change it made, before and after.

4\. The evaluator ignores the report. It reran both test suites in the builder's worktree, took four screenshots, and wrote its own script to tab into the search box, closing the gap the builder left.

\`\`\`json { "ticket": "T-002", "verdict": "PASS", "checks": { "check": "pass", "e2e": "pass" }, "criteria": \[ { "n": 6, "met": true, "evidence": "Pressing Tab reaches the box at both widths and in both themes, with computed outline '2px solid' in the --focus color." } \] } \`\`\`

5\. The approver runs the escalation check. Eight files and 171 changed lines trip none of the hard rules, so it reads the diff and decides.

\`\`\`json { "ticket": "T-002", "decision": "MERGE", "reason": "The escalation check passed and the change is a client-only search box that stays within the spec, with no changes to stored data, security or the server." } \`\`\`

6\. T-011 had merged a few minutes earlier, so the merge queue reran the checks on the combined code before committing.

\`\`\`plaintext $ npm run factory -- merge T-002 worktree-agent-ad561de7bc404e381 {"id":"T-002","result":"merged","branch":"worktree-agent-ad561de7bc404e381"} \`\`\`

Every step is recorded in factory/runs/T-002.json. From spec to merge took nine minutes, and this is what landed on main.

# Two tickets in parallel

You can also run multiple tickets in parallel, which is exactly what the factory is built for.

In this example, I ran two tickets simultaneously: one to add the search box we saw earlier, and another to add a dark mode toggle.

Once both tickets were complete, the factory created a consolidated PR on GitHub. You can review all the changes in that PR. Here’s what it looks like.

![[笔记同步助手/images/d13f35b8ca3935a606b3af90ac150754_MD5.png]]

It also shows a side-by-side comparison of your app before and after the feature is added using screen shots:

![[笔记同步助手/images/35c6ee3ae981b89a78a50915254e2025_MD5.png]]

## Bringing the factory to your own project

The factory is not tied to the demo app. The agents, skills, hooks and CLI live in the plugin, and your repository keeps only its own config, tickets and run records.

The easiest way to do it is by using the following prompt. Just give this to your coding agent and it'll set up the factory for the project where your agent is running:

\`\`\`plaintext Set up the AI software factory from https://github.com/patchy631/ai-software-factory in this repository.

1\. Read that repo's README, especially "Bring the factory to your own codebase". 2. Check this project against its readiness list: Node 22.18+, jq, a clean and green default branch, and one command each for setup, check (lint or type check plus unit tests, about a minute), e2e and screenshot. Use \`true\` for e2e or screenshot if one doesn't apply. Run each command. Tell me what passes and what's missing or flaky, and propose fixes. Don't change product code without my OK. 3. If there's no CLAUDE.md, draft one with the stack, commands, layout and conventions, and show it to me before saving. 4. Install the plugin at project scope: claude plugin marketplace add patchy631/ai-software-factory --scope project claude plugin install factory@ai-software-factory --scope project 5. Prepare my answers for /factory:init: - the four commands - the paths a person must always review: auth, billing, infra, CI config, dependency manifests, migrations, .claude/ and factory/ - a suggested maxDiffLines - 3 to 5 small starter tickets taken from real gaps in this codebase, each with clear acceptance criteria 6. Stop. Don't commit anything. Tell me to restart Claude Code and run /factory:init, and give me your notes from step 5 to use there. \`\`\`

## Using plugin

Now let's look at how you can use it as a plugin. First, try it on the paper tracker, it takes four commands.

\`\`\`bash git clone https://github.com/patchy631/ai-software-factory.git ai-software-factory && cd ai-software-factory npm ci && npx playwright install chromium npm run check && npm run e2e claude --plugin-dir plugins/factory \`\`\`

Inside Claude Code, /factory:board lists the tickets and /factory:run 1 sends one down the line.

Installing it in your own repository takes two commands from its root, and then the plugin fits itself to your project:

\`\`\`bash claude plugin marketplace add patchy631/ai-software-factory --scope project claude plugin install factory@ai-software-factory --scope project # then, inside Claude Code /factory:init \`\`\`

/factory:init finds your install, check, end-to-end and screenshot commands and runs each to confirm it works. It writes them into factory/config.json with the permissions builders need and the paths that always go to a person, such as migrations, auth and CI config, and asks once before writing anything.

The one hard requirement is a single check command that runs your type checks and tests and passes on a clean checkout, because every station verifies against it.

One setup step is easy to miss. Headless runs, including the GitHub issue listener, ignore the project's .claude/settings.json until the folder has been trusted once in an interactive Claude Code session.

Every station runs on your Claude plan and shares its usage limits, and a single ticket already means at least four agent sessions. A good start is /factory:run 1 on a small, well-specified ticket, adding parallel builders only as fast as you can review what escalates.

Manufacturing calls this pacing production to demand, and a factory that outruns its reviewers only builds up a queue of changes nobody has reviewed.

The README covers the rest, including getting a repo ready, every config key, a Python example and customizing the plugin.

# The key takeaway

An AI software factory is not a smarter agent. It is a process around ordinary agents, with stations, independent checks, a way to stop, and a record of everything that went through it. The verification around the agents is what makes their output trustworthy.

Four ideas carry the design.

-   Define done before anyone builds. Every station grades against a spec with checkable criteria.
-   Give every builder its own station. One worktree per agent and one merge at a time keep parallel work from colliding.
-   Never let the builder grade its own work. A read-only evaluator collects its own evidence, and hard rules decide what a person must see.
-   Record every run and improve the line. One fix to an agent's instructions improves every ticket after it.

Treat the repo as a template, not something to copy. Its four stations are one working example, and yours might add a security-review station, a performance check, a migrations skill or an agent that knows your design system. Each is another plain file in the plugin or another entry in factory/config.json.

The line also improves itself. Escalations, failed inspections and rejections leave a record in factory/runs/ and factory/kaizen.md, and fixing the line there makes every later run better, so quality keeps pace with output.

Point it at work you can specify and keep a person on what escalates. The engineer's job shifts from writing each change to designing the line that writes them.

The factory, the paper tracker and its backlog are open source in the repo, with a README covering setup, configuration and customization. It runs on your existing Claude plan, so one ticket through the line is enough to see it work, and the next step is designing a line of your own.

![[笔记同步助手/images/a8f7de13235a4bcc8cf7f013f5a977d3_MD5.jpg]]

---

Thanks for reading.

Cheers! :)

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/cf_aa930ee6-bf80-4123-8ea4-28e61632ed62?u=https%3A%2F%2Fx.com%2Fakshay_pachaar%2Fstatus%2F2129640314420052121)
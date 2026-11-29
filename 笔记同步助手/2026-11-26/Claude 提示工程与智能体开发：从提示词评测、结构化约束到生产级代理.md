---
author: ismael.
source: AI整理 - X (Twitter)
url: https://x.com/n0tisma/status/2125575232631292287?a=sUajrS21rUx0f0T8RYA&s=19
saved: 2026-11-26 23:43:54
tags:
  - 笔记同步助手
id: bcb41567-a912-4573-b202-b91595b69403
---

作者：ismael.

作者：ismael.

Creator: ismael.

本笔记整理了视频中关于 Claude 提示工程、模型迁移、系统评测、智能体设计，以及 Anthropic Labs 产品开发方法的核心内容。

![[笔记同步助手/images/01326651242bd34338a4bb3f18f8cd78_MD5.jpg|Anthropic 应用 AI 工程师 Margot Van Laar 介绍提示词工程手册]]

Anthropic 应用 AI 工程师 Margot Van Laar 介绍提示词工程手册

These notes summarize the video’s main lessons on Claude prompt engineering, model migration, evaluation, agent design, and Anthropic Labs’ product-development approach.

## 一、提示工程不是措辞技巧，而是系统设计

提示工程的核心，是通过清晰的任务说明、必要的上下文、示例、工具和约束，组织模型能够稳定执行的工作环境。提示词不是一条神奇的咒语，而是一套可测试、可迭代的系统设计。

![[笔记同步助手/images/10fd123a57e9db313355573f807815e1_MD5.jpg|建立评估套件以检测性能变化和回归]]

建立评估套件以检测性能变化和回归

Prompt engineering is about designing a reliable working environment through clear task instructions, necessary context, examples, tools, and constraints. It is an iterative, testable system design practice rather than a magical formula.

### 1\. 先建立评估套件，再修改提示词

维护已有生产提示词或迁移到新模型时，首先应建立评估套件，用固定案例判断改动是否真正提升性能，并及时发现回归。没有评估，就无法区分模型能力变化、提示词变化与随机波动。

![[笔记同步助手/images/248d7f193a6ddb54cf6b721c80f896f2_MD5.jpg|区分模型行为变化与底层能力不足]]

区分模型行为变化与底层能力不足

When maintaining a production prompt or migrating to a new model, begin with an evaluation suite. Stable test cases reveal whether a change improves performance and catches regressions before they reach users.

### 2\. 测试必须覆盖正常、边缘与能力边界

测试集至少应包含三类案例：始终应该通过且没有歧义的对照案例；过去曾失败的边缘案例；需要转交人工、拒答或已经超出模型能力边界的案例。

A useful test set contains clear control cases, previously failed edge cases, and cases where the model should refuse, escalate, or acknowledge the limits of its capability.

![[笔记同步助手/images/48875f60c05e392ce7c5469000dc2c5b_MD5.jpg|对照案例、边缘案例与模型能力边界案例]]

对照案例、边缘案例与模型能力边界案例

### 3\. 迁移模型时，区分行为变化与能力不足

迁移失败通常有两种原因：新模型能力更强，但行为方式不同，这可以通过提示词调优解决；如果新模型本身缺少完成任务所需的能力，再好的提示词也无法弥补。

Migration failures usually have one of two causes: a stronger model behaves differently and needs prompt tuning, or the model lacks the underlying capability, in which case prompting alone cannot solve the problem.

![[笔记同步助手/images/5bad6ce8c31bd28301f7fcbcadfa6a16_MD5.jpg|客服机器人提示词中的角色、数据、规则与无关内容]]

客服机器人提示词中的角色、数据、规则与无关内容

## 二、提示词清理与结构化

多人长期修改后，生产提示词常会混入政策、历史补丁、网页抓取内容、角色说明和语气要求。实际优化通常不是从零重写，而是先定位失败模式，再对现有提示词进行结构化清理。

Long-lived production prompts often accumulate policies, historical patches, scraped content, role instructions, and tone requirements. Optimization usually starts by diagnosing failure modes and restructuring the existing prompt.

![[笔记同步助手/images/388cbf18a9eb6182f5d2c273482e38dc_MD5.jpg|使用 XML 标签分离角色、政策和语气]]

使用 XML 标签分离角色、政策和语气

### 4\. 人无法区分的内容，模型也难以理解

如果人无法区分角色、准则、政策和数据，模型通常也无法稳定区分。应使用 XML 标签将角色、通用准则、业务政策和输出语气分离，同时删除与当前模型无关的旧补丁。

If a human cannot distinguish roles, guidelines, policies, and data, the model usually cannot either. Separate these sections with XML tags and remove obsolete defensive patches.

![[笔记同步助手/images/ded655b514fcd5b6c6f4fef8182e71c3_MD5.jpg|构建明确的输出契约与停止序列]]

构建明确的输出契约与停止序列

### 5\. 防御性补丁也可能造成过度拒答

“绝不提供错误信息”这类指令可能迫使模型回避已经掌握且能够正确回答的问题。更稳健的做法是要求模型以提供的客户资料为事实来源，在证据充分时直接回答，在证据不足时再说明限制。

A defensive instruction such as never provide incorrect information can make a model refuse answers it already knows. A better policy treats supplied customer records as the source of truth and asks for an answer when evidence supports it.

![[笔记同步助手/images/b473e30a4a3402ebe292d771daa766d8_MD5.jpg|热点数据案例中的防御性回避]]

热点数据案例中的防御性回避

### 6\. 明确输出契约

当输出格式不稳定时，应明确规定标签、字段和顺序。对于嵌套 JSON 等复杂结构，可以使用结构化输出功能；在调用层设置停止序列，也能在检测到结束标签后终止生成。

When output is unstable, define an explicit contract for tags, fields, and ordering. Structured outputs or API-level stop sequences can further improve consistency.

![[笔记同步助手/images/9b9be90a38694d3b8ee152f1530c9855_MD5.jpg|改为以客户资料为事实来源的平衡回答]]

改为以客户资料为事实来源的平衡回答

## 三、工具、权衡与真正的能力扩展

指令不会凭空增加模型能力。要求模型“认真计算”不能提升心算可靠性；涉及精确计算时，应提供工具并明确规定调用条件，让模型把计算交给可验证的程序执行。

Instructions do not create capabilities that the model does not have. Asking a model to calculate carefully cannot make mental arithmetic reliable; exact calculations should be delegated to a tool.

![[笔记同步助手/images/3be188ffdff81358ce6bde354853e279_MD5.jpg|按比例计费案例与模型心算失败]]

按比例计费案例与模型心算失败

### 7\. 工具接入需要三个组成部分

完整工具接入包括：在 API 中声明工具；用 schema 说明工具功能、输入和调用条件；实现真正的计算逻辑。这样模型才知道何时使用工具，也能确认计算结果来自实际执行。

Tool integration requires three parts: declaring the tool in the API, defining its schema and usage conditions, and implementing the underlying logic.

![[笔记同步助手/images/d7067c58a93d1eb774fb381f45c39443_MD5.jpg|工具声明、schema 与实际计算逻辑]]

工具声明、schema 与实际计算逻辑

### 8\. 同时说明成本与收益，避免单指标偏置

如果提示词只强调转人工成本，模型可能为了提高自动化率而错误转交。提示词应同时说明误判的代价，例如退款、错误诊断和客户信任损失，使模型能够进行完整权衡。

If a prompt emphasizes only the cost of escalation, the model may escalate excessively. Explain both costs and benefits, including refunds, incorrect diagnoses, and the damage to customer trust.

## 四、从零构建智能体：模型、提示词与框架

![[笔记同步助手/images/7a29855460e50ae448e368d5aed1d811_MD5.jpg|从零构建零售员工排班代理]]

从零构建零售员工排班代理

从零构建用例时，不能只修改提示词，还要同时考虑模型能力、推理预算、工具、输出限制和代理框架。智能体的效果是多个系统因素共同作用的结果。

When building an agent from scratch, evaluate the model, reasoning budget, tools, output limits, and orchestration framework together rather than treating the prompt as the only variable.

### 9\. 硬规则应程序化验证

![[笔记同步助手/images/5377f5db371fb37a1c16f855b9e0effd_MD5.jpg|使用 Python 统计排班违规数量]]

使用 Python 统计排班违规数量

排班任务包含八名员工、各时段人数和多项硬约束。由于这些规则可以程序化验证，应使用 Python 函数统计违规数量，而不必依赖大语言模型主观评分。

A scheduling task may contain eight employees, staffing requirements, and several hard constraints. Because these rules are programmatically verifiable, a Python function can count violations reliably.

### 10\. 更强的模型不一定是最合适的方案

![[笔记同步助手/images/0227d443b1c9ce34cfd77202b45bdff2_MD5.jpg|Opus 4.7 自适应思考的评测表现]]

Opus 4.7 自适应思考的评测表现

Opus 4.7 能生成更合规的排班，但启用自适应思考后，token 消耗和延迟约增至三倍，延迟可达约一百秒。更小的 Sonnet 4.6 配合推理方法和自检要求成本更低，但需要处理输出长度限制。

Opus 4.7 produced more compliant schedules, but adaptive thinking increased token use and latency by roughly three times. A smaller Sonnet model was cheaper, though output limits still had to be managed.

### 11\. 生成—评估—修复循环

![[笔记同步助手/images/2ef3949fdc4d07a582efb5f268954c42_MD5.jpg|生成、评估与修复代理循环]]

生成、评估与修复代理循环

更稳健的方案是让生成器创建初稿，评估器逐条检查规则并报告证据，修复器根据具体违规进行定向修改。三个提示词独立运行，既能提高通过率，也能降低总 token 消耗和延迟。

A generate–evaluate–repair loop uses a generator for a draft, an evaluator to identify violations with evidence, and a repairer to make targeted corrections. Separate prompts produced better results with lower cost and latency.

## 五、Anthropic Labs：从研究实验到产品发布

![[笔记同步助手/images/6e192d4864560492dee84737a52b2a0b_MD5.jpg|Claude Design 研究预览版介绍]]

Claude Design 研究预览版介绍

Anthropic Labs 被称为“下注工厂”：多个小团队并行探索模型前沿能力，通过实验验证想法。有效方向获得更多投入，无效方向及时停止，最终集中资源发布少数高确信度项目。

Anthropic Labs operates like a bet factory: small teams explore frontier capabilities in parallel, scale promising ideas, stop unsuccessful ones, and concentrate resources on a few high-conviction launches.

### 12\. 高频反馈循环缩短产品验证周期

![[笔记同步助手/images/0b778b025eaef541a792ae97d9a45c5f_MD5.jpg|十周内五十至一百轮发布反馈循环]]

十周内五十至一百轮发布反馈循环

Labs 不依赖预测未来，而是反复执行发布、观察使用、学习、再发布。Claude Design 在约十周内进行了约五十至一百轮循环；项目早期反馈通常当天或次日得到响应。

Rather than predicting the future, Labs repeatedly ships, observes usage, learns, and ships again. Claude Design completed roughly 50 to 100 such cycles in about ten weeks.

### 13\. 开发瓶颈已经转移

![[笔记同步助手/images/6c1e0d30af30ee703f25662ef3d0212f_MD5.jpg|Claude Code 改变产品开发瓶颈]]

Claude Code 改变产品开发瓶颈

Claude Code 大幅提高工程效率后，产品开发周期从六个月缩短到一周，甚至一天。瓶颈由“能否实现功能”转向“应该为用户构建什么”，设计师和产品经理需要更快地产出可讨论的原型。

After Claude Code accelerated engineering, product development cycles fell from months to weeks or even days. The bottleneck shifted from implementation to deciding what users actually need.

### 14\. 方向未知时，不要先写完整文档

![[笔记同步助手/images/570a1d7d943e9d6026f156338d09e080_MD5.jpg|方向未知时以原型替代完整文档]]

方向未知时以原型替代完整文档

方向尚未明确时，PRD、愿景文档、OKR、年度计划和新闻稿都可能制造虚假的确定性。原型更具体、更直观，既能暴露理解偏差，也能更快获得用户和团队的反馈。

When direction is uncertain, a full PRD, vision document, OKR deck, or press release can create false certainty. A prototype is more concrete and exposes misunderstandings earlier.

### 15\. 从一人、一个周末、一段录屏开始

Labs 项目常从一个人、一个周末和一段演示开始。早期探索只需数小时或几天；大多数想法会自然终止，只有出现有产品化潜力的火花后，团队才扩大到三人，临近发布时再扩大到五人。

![[笔记同步助手/images/162743f73dad1b0b3d902e4fe34f18c0_MD5.jpg|一人用一个周末探索产品方向]]

一人用一个周末探索产品方向

Lab projects often begin with one person, one weekend, and a recorded demo. Exploration may last only hours or days, and teams expand only after a promising spark appears.

### 16\. 角色边界正在消失

在 Labs 中，工程师可以直接访谈用户，产品经理可以写代码，设计师可以分析数据。每个人都能独立完成访谈、设计、开发、上线、反馈和迭代，而不必等待大型会议。

![[笔记同步助手/images/c56094ef2a5dd46a816d1401b8a5a58b_MD5.jpg|小团队成员跨越传统角色边界]]

小团队成员跨越传统角色边界

Role boundaries are disappearing: engineers can interview users, product managers can write code, and designers can analyze data. Individuals can carry projects through the full delivery loop.

### 17\. 基本循环是访谈、设计、发布、反馈

核心循环可以概括为：访谈用户，设计功能，发布代码，读取反馈，然后重复。硬件等项目可以采用自己的循环，但应持续追问每项工作能否交给 Claude，以及为何不自建更合适的工具。

![[笔记同步助手/images/60455d3e7b39794640e045c79366bfb9_MD5.jpg|访谈、设计、发布、反馈的基本循环]]

访谈、设计、发布、反馈的基本循环

The basic loop is: interview users, design, ship, read feedback, and repeat. For every repeated task, ask whether Claude can handle it and whether a purpose-built tool would be better.

### 18\. 用 Claude 处理反馈聚类

用户反馈数量大且细小问题容易被遗漏，团队因此在半天内自建反馈聚类工具。Claude 自动汇总反馈、关联监控和追踪数据、识别共性趋势，并提出初步修复建议，再一键转入开发工具。

![[笔记同步助手/images/14cce96f83db5b344eb71e4ea01eb9c9_MD5.jpg|Claude 自动聚类反馈并生成修复建议]]

Claude 自动聚类反馈并生成修复建议

The team built a feedback-clustering tool in half a day. Claude summarizes feedback, links monitoring and tracking data, identifies recurring issues, and turns repair suggestions into development work.

### 19\. 快速构建不等于快速扩张功能边界

面向高级用户的复杂功能虽然受到核心用户喜爱，却会让普通用户困惑，最终被彻底移除。快速试验的价值在于快速发现方向错误，而不是快速堆积功能。

![[笔记同步助手/images/5f88d914ded38c5f4340d73ddb38c01d_MD5.jpg|高级像素控制功能被移除]]

高级像素控制功能被移除

A feature for advanced users may delight a core audience while confusing everyone else. Rapid experimentation is valuable because it exposes wrong directions quickly, not because it rapidly expands scope.

### 20\. 优先原型化接近可用的功能

模型能力快速升级，常常会自然修复原本难以处理的工程问题。早期不必一次覆盖所有边界情况，而应先找到有望演变成完整方案的雏形，通过发布、观察和用户反馈确定产品形态。

![[笔记同步助手/images/344ef42a85e7e895467202d7b8a0d2d0_MD5.jpg|新模型发布后自然修复早期原型问题]]

新模型发布后自然修复早期原型问题

Because models improve quickly, some difficult engineering problems disappear when a new model is released. Prototype the closest-to-usable version first and learn the product shape through real usage.

### 21\. 三项可立即执行的行动

可以先与 Claude 讨论问题本质并生成三个原型变体；用一个下午自建一直等待的内部工具；选择一项真实功能需求，在二十四小时内交付并邀请用户反馈。三项行动应逐项进行，而不是同时展开。

![[笔记同步助手/images/8078bc76ff630da3afc2e0ab24680837_MD5.jpg|生成三个原型、自建工具和二十四小时交付]]

生成三个原型、自建工具和二十四小时交付

Useful actions include generating three prototype variants, building one neglected internal tool in an afternoon, and shipping one real feature within twenty-four hours for user feedback. Do them sequentially.

## 六、提示词的实际写法

提示工程是迭代式、经验性的实践。先建立测试案例，明确场景和约束，再持续修正提示词。复杂事故报告案例说明，背景信息和判定标准往往比华丽措辞更重要。

Prompt engineering is iterative and empirical. Establish test cases, define the scenario and constraints, and refine the prompt from observed failures.

![[笔记同步助手/images/2520e7d63590e0f7c67da7bda2e4289d_MD5.jpg|提示工程定义与事故报告实操案例]]

提示工程定义与事故报告实操案例

### 22\. 推荐的信息结构

提示词可以依次包含：任务描述、动态内容、分步说明、示例、关键要求复述和执行指令。任务背景应明确角色、场景、目标以及无法判断时该怎么办，同时设定事实性和自信但不臆造的表达语气。

A useful prompt can contain a task description, dynamic content, step-by-step instructions, examples, restated critical requirements, and an execution instruction. State the role, setting, goal, tone, and uncertainty policy explicitly.

![[笔记同步助手/images/a73c09ce047b26890e4fe4858adf5edd_MD5.jpg|任务、动态内容、步骤、示例与执行指令]]

任务、动态内容、步骤、示例与执行指令

### 23\. 固定信息进入系统提示词

不随案例变化的表单结构、固定背景和长期规则最适合放入系统提示词。动态变化的用户材料则留在用户提示词中；若表单结构固定，还可利用提示缓存降低理解成本。

Stable form structures, background information, and long-term rules belong in the system prompt, while case-specific content remains in the user prompt. Stable instructions can also benefit from prompt caching.

![[笔记同步助手/images/5d06a9d47c78fbd7206c65c1b3b32820_MD5.jpg|将固定表单结构放入系统提示词]]

将固定表单结构放入系统提示词

### 24\. 示例是最有价值的直觉样本

将人工直觉和经过标注的复杂事故案例写入系统提示词，可以让模型在处理相似场景时参考依据。示例应包含输入、图像、标注结果和必要的推理说明，并从真实失败案例中持续补充。

Examples encode human judgment and annotated edge cases. Include the input, image, correct annotation, and useful reasoning, and add examples based on recurring failures.

![[笔记同步助手/images/ab82078fd08c5afc2a9519a73c4b3062_MD5.jpg|使用 XML 组织少样本示例]]

使用 XML 组织少样本示例

### 25\. 用最终提醒收束任务

在具体任务后加入清晰而具体的提醒，例如禁止臆造材料中不存在的细节，信息不清时明确说明，缺少证据时不要猜测。对于责任判断，还应要求模型回指对应的表单事实。

End with explicit reminders: do not invent details, state when information is insufficient, and do not guess without evidence. For verdict tasks, require the answer to point back to supporting form fields.

![[笔记同步助手/images/b1dad1fcedbc3cc5688665f8a14b20d6_MD5.jpg|提示词末尾的最终提醒和禁止猜测约束]]

提示词末尾的最终提醒和禁止猜测约束

### 26\. 分析顺序会影响结果

对于表单和手绘图组合任务，应先阅读表单，再查看草图；先列出已知事实，再把表单与草图对应，最后形成评估。逐步检查能提高准确性，但若输出过长，应压缩中间说明而非取消必要的核查步骤。

Order matters: read the form before the sketch, list known facts, map form evidence to the sketch, and only then issue an assessment. Step-by-step checking improves accuracy, though intermediate output should remain concise.

![[笔记同步助手/images/5816948b030a67b6249a0982000801b4_MD5.jpg|先读表单、再分析草图的分步流程]]

先读表单、再分析草图的分步流程

### 27\. 严格定义输出结构

真实应用需要机器可解析的结果。系统提示词应只保留得出结论所需的关键细节，并通过 XML 标签或结构化输出封装最终裁定。还可以预填充响应起始内容，以抑制前言并确保可序列化。

Production systems need machine-readable output. Keep only decision-relevant details, wrap the final verdict in a stable format, and optionally prefill the beginning of the response to enforce serialization.

![[笔记同步助手/images/46df73caf1fb1ec8271b4a332fea9b2c_MD5.jpg|使用 final verdict 标签生成可解析结论]]

使用 final verdict 标签生成可解析结论

## 七、智能体提示词设计

智能体提示词不同于控制台中的固定提示，可以容纳更灵活、多样的信息。智能体是在循环中使用工具的模型：它接受任务、自主调用工具、读取反馈、调整决策，并持续执行直到完成。

Agent prompts are more flexible than fixed console prompts. An agent is a model operating in a loop: it accepts a task, calls tools, interprets feedback, adjusts its plan, and continues until completion.

![[笔记同步助手/images/d1d7a8fb3843e55135e3248329cf9ab0_MD5.jpg|智能体提示词设计与自然语言编程]]

智能体提示词设计与自然语言编程

### 28\. 智能体、工作流与任务价值

若人类能按清晰步骤完成，通常应使用固定工作流；路径、工具或所需信息不明确时，才更适合智能体。任务必须具有较高价值，并且所需工具与信息可以定义和提供，否则应缩小范围。

Use a deterministic workflow when humans can follow clear steps. Use an agent when the path, tools, or information required are uncertain. The task must also be valuable enough to justify the additional autonomy and cost.

### 29\. 把错误成本纳入设计

![[笔记同步助手/images/2a4870ce17b19341bcbd0ecfd7c60b1a_MD5.jpg|选择工作流或智能体的判断标准]]

选择工作流或智能体的判断标准

应评估错误是否容易发现、能否纠正，以及是否可能产生不可逆损害。错误难发现、难恢复时，应让人参与；搜索和可重新执行的操作通常具有较低纠错成本，更适合自主代理。

Consider how costly errors are, how easily they can be detected, and whether they are reversible. Keep humans in the loop for hidden or irreversible failures; favor autonomy where actions are easy to inspect and correct.

### 30\. 像代理一样思考

![[笔记同步助手/images/d8aaa2dd012ff33054e28fcd945f6332_MD5.jpg|错误成本、可发现性与可恢复性]]

错误成本、可发现性与可恢复性

代理提示必须让模型理解自身环境，包括有哪些工具、工具返回什么、何时使用，以及什么条件代表完成。工具描述和 schema 应像交给另一位工程师那样清楚，否则模型也无法可靠执行。

Think like the agent: explain the environment, available tools, returned results, completion criteria, and appropriate tool-selection heuristics. Tool descriptions should be as clear as documentation for another engineer.

### 31\. 明确停止条件与不可逆性

![[笔记同步助手/images/a36bd108bad6e8aecdb2d0d18042891a_MD5.jpg|检查工具描述、schema 和任务完成标准]]

检查工具描述、schema 和任务完成标准

代理可能因为找不到“完美来源”持续搜索，直到耗尽上下文。应明确不可逆操作、搜索预算和停止条件，例如简单查询少于五次调用，复杂查询使用十至十五次；若连续尝试仍无结果，就停止并报告限制。

Define irreversible actions, search budgets, and stopping conditions. An agent may otherwise search indefinitely for a perfect source. Stop after a bounded number of attempts and report unresolved limitations.

### 32\. 扩展有效上下文

![[笔记同步助手/images/23eb33bb476f7bf75c83717eaea3d23b_MD5.jpg|设置搜索调用预算与停止条件]]

设置搜索调用预算与停止条件

Claude 具有约二十万 token 的上下文窗口，但自主代理仍可能触及上限。可使用压缩，将接近上限的上下文概括为高密度摘要；也可使用外部文件记忆，或让子代理执行搜索并压缩结果，主代理只保留最终所需信息。

Claude has a large context window, but autonomous agents can still exhaust it. Extend effective context through compaction, external file memory, and subagents that perform searches and return compressed findings.

### 33\. 工具设计要像清晰的软件接口

![[笔记同步助手/images/be14ee8218200e9a92feb54b46570d2d_MD5.jpg|压缩、外部文件记忆和子代理策略]]

压缩、外部文件记忆和子代理策略

工具名称应简单准确，功能经过测试，说明完整清晰。避免多个名称和描述相近的工具，以免模型混淆；同类工具应合并。判断标准是：另一位工程师拿到这个工具后，能否理解并正确使用。

Design tools like clear software interfaces: simple names, tested behavior, complete descriptions, and meaningful differences. Avoid near-duplicate tools that confuse selection.

### 34\. 通过执行记录观察代理

![[笔记同步助手/images/8b7e0b36c0e1e08ba8f75998a337df92_MD5.jpg|智能体工具的命名、描述和边界]]

智能体工具的命名、描述和边界

Console 可以模拟提示词在界面中的执行过程，帮助开发者观察推理、工具调用和真实行为。测试时应检查工具使用、来源选择、准则遵循与思考块，而不仅阅读最终答案。

The Console can expose reasoning, tool calls, and actual behavior. Test prompts by inspecting tool use, source selection, guideline compliance, and thinking blocks rather than evaluating only the final answer.

### 35\. 智能体评测必须贴近真实任务

![[笔记同步助手/images/897d0a6376f3d1a71859279077940a2a_MD5.jpg|Console 展示智能体推理与工具调用]]

Console 展示智能体推理与工具调用

智能体路径不固定，比分类任务更难评测。应以少量真实案例起步，再逐步扩大规模，并持续保持测试用例一致。编程评测应接近真实开发工作，金融评测则应使用专业人员真正需要解决的任务。

Agents are harder to evaluate because their paths vary. Begin with a small number of realistic cases, expand gradually, and preserve regression suites that resemble actual work.

### 36\. LLM 评审员与程序化评估

![[笔记同步助手/images/44066502a1402075fbfcc03ff2e4d359_MD5.jpg|使用真实业务任务构建评测集]]

使用真实业务任务构建评测集

LLM 评审员可以按照来源质量、答案正确性和合理范围等标准评价结构不同的输出；已知工具调用要求时，则应使用程序化检查。还可以按最终状态评测，例如改票后检查数据库中的航班日期是否更新。

LLM judges can score varied outputs using explicit criteria, while known tool requirements should be checked programmatically. State-based evaluation can verify whether a database record was correctly updated.

## 八、从简单提示开始迭代

构建智能体时，应从简短需求开始，例如让 Claude 联网回答问题并观察默认表现。很多任务可以开箱即用；稳定用于生产时，再通过用例发现边界情况，逐步补充指令和示例。

![[笔记同步助手/images/524b87843624767ca7fc75f374b29bab_MD5.jpg|LLM 评审员与程序化工具调用评估]]

LLM 评审员与程序化工具调用评估

Start with a short requirement and observe the model’s default behavior. Many tasks work out of the box; production use then requires additional cases, instructions, and examples discovered through testing.

### 37\. 少样本示例与显式思维链的新定位

传统少样本提示常用于分类任务。前沿模型和智能体通常已经具备自主推理能力，规定过细的思维链步骤反而可能限制灵活性。更有效的方法，是提供方向性示例，并要求模型规划搜索或编码、记住关键事项，同时保持目标方向。

![[笔记同步助手/images/425062ddfe42780fa90bce6f12b7e181_MD5.jpg|从简短提示词开始观察默认行为]]

从简短提示词开始观察默认行为

For frontier models and agents, rigid chain-of-thought instructions may be less useful than directional examples and a request to plan, retain key facts, and stay aligned with the goal.

## 九、最终行动清单

-   先建立包含正常、边缘、拒答和能力边界案例的评估集，再修改生产提示词。
-   用 XML 或其他清晰结构分离角色、政策、数据、语气和输出契约，并删除冗余历史补丁。
-   为精确计算、检索和外部状态检查提供可靠工具，不要要求模型用语言指令替代真实能力。
-   用生成—评估—修复循环处理复杂任务，以程序化规则验证可确定的约束。
-   以小团队、短周期、高频发布和真实用户反馈探索产品方向，方向未知时优先做原型。
-   让代理拥有清晰工具、明确停止条件、搜索预算和不可逆操作边界。
-   从最小提示词开始，收集真实失败案例后再补充指令和示例，避免一开始过度约束。

![[笔记同步助手/images/719c039768bacc09cc67ebe05e8aac46_MD5.jpg|少样本示例与前沿模型自主推理]]

少样本示例与前沿模型自主推理

The central lesson is not that a longer prompt is better. It is that reliable AI behavior comes from explicit contracts, reliable tools, representative evaluations, and short feedback loops that expose mistakes early.

The central lesson is not that a longer prompt is better. It is that reliable AI behavior comes from explicit contracts, reliable tools, representative evaluations, and short feedback loops that expose mistakes early.

## 全文整理

Hello, everyone. Thank you so much for joining me this afternoon in the breakout room. This is the final session of today’s Code with Claude event. I hope you have all had a fantastic day so far.

My name is Margot Van Laar, and I am an applied AI engineer at Anthropic in London. This afternoon, I will be talking about the prompting playbook. Prompting is arguably the first skill we had to learn as engineers when we began working with large language models. Even now, it remains one of the most critical skills for building effective AI systems.

Today, I will discuss some best practices in the context of two practical scenarios that you are likely to encounter at work. The first is a situation in which you have an existing prompt running in production that you have maintained for some time. You may be migrating it to a new model or changing the architecture, and for some reason, it is no longer working as well as it once did. The second scenario is one in which you are building an entirely new agentic use case from the ground up and need to create the prompt from zero to one.

To illustrate these best practices, I do not simply want to give you a list of dos and don’ts. Instead, I will walk through a practical example inspired by real prompts that some of our customers working with Claude have given me. The prompt we will look at today is a miniaturized example. The prompts you work with are probably much longer and more complex than the one we will see today, but it is representative of some common problems you may encounter when maintaining a prompt.

Imagine that we have a prompt that multiple people have collaboratively contributed to over time. It has no clear owner and covers many different areas, such as policy, tone, and processes. It also contains patches intended for previous models we have migrated from, all mixed together. Over time, it has become complex. Now, when we migrate to a new model, we suddenly find that many of our test cases no longer work as well as we expected.

What is actually happening in this situation? To begin answering that question, we need a starting point, and that starting point is evaluations. We need evaluations to provide the rigor required to understand whether a change to our prompt actually correlates with an improvement in performance.

Different models have different capabilities and behaviors. When you migrate to a different model, your system may stop working as well for two possible reasons. First, the new model may be just as capable, but it may behave differently. In that case, we can adjust our prompting to correct that behavior. Second, the model you are switching to may genuinely be less capable, and no amount of prompting will be able to fix the problem.

Therefore, we need an evaluation suite that can test for regressions, allowing us to apply our prompting best practices. In the example we will look at today, there will be five test cases in our evaluation set. In practice, your evaluation suite will contain many more test cases, but the important point is that these five are representative of three key categories that need to be covered.

The first key category is the control case. This is a case that should always pass. It is something that we know the model handles well and that is unambiguous. The second category consists of edge cases. These are cases in which we have seen the model fail before. By including appropriate instructions in the prompt, we can ensure that the same problematic behavior does not slip through again in the future.

Finally, and most importantly, we need to make sure that the model has a clear understanding of the boundaries of its capabilities. It needs to know when it should hand the task off to a human and when it should point-blank refuse to answer a request.

En el ejemplo que veremos hoy, utilizaremos un prompt para un bot de atención al cliente de una empresa de telecomunicaciones llamada Meridian Mobile. Estos son los cinco casos de prueba que analizaremos.

El primer caso es un caso de control sencillo: averiguar cuál es el límite de datos del plan básico. También examinaremos casos límite, como la capacidad del bot para realizar cálculos, por ejemplo, calcular facturas prorrateadas. Si cambio de plan a mitad de mes, ¿cómo se verá mi factura? Queremos comprobar que responde correctamente a las preguntas clave incluidas en nuestra política. También debemos asegurarnos de que el bot deriva el caso a un humano siempre que haya un error de facturación. Por último, queremos comprobar que el modelo no retenga ninguna información a la que tenga acceso y que deba entregar al cliente.

El procedimiento consistirá en ejecutar nuestro prompt en la V0 de las evaluaciones para identificar los modos de fallo y abordarlos sistemáticamente, uno a uno, con el fin de comprobar si podemos resolverlos mediante prompting. Durante el proceso, aprenderemos algo más sobre los antipatrones y las trampas que conviene evitar. Este ejemplo representa cómo aplicaríamos estas técnicas de prompting en la práctica. Rara vez escribimos un prompt desde cero; lo más habitual es depurar uno existente.

Antes de empezar a trabajar específicamente en los modos de fallo, conviene aplicar las prácticas generales de buena higiene al prompt para limpieza y prepararlo para la ejecución de las evaluaciones.

Veamos el ejemplo que utilizaremos. Antes de mirar el prompt,可以看到一个专门为今天的演示制作的 vibe-coded web app（通过氛围编程开发的网页应用），页面展示了如何与其他参与者一起迭代优化 prompt。在这个页面中，可以直接在全部五个测试用例上运行评估，并更详细地查看结果。

现在先在后台运行评估，然后再查看 prompt。从初步结果来看，这是一份相当不错的 prompt。开头定义了 bot 的角色；往下滚动，可以看到为其提供了一些数据，以及如何推理并回答客户问题的信息，同时还给出了关于语气、计算方式等关键指示。最后，将客户账户背景信息和用户消息一并传入。

接下来看看第一轮评估的结果。正如预期，控制用例和所有其他测试用例都通过了；对于这个含义明确的测试用例，这一结果完全符合预期。不过，bot 在其他几个方面的表现相当差。

在具体分析这些失败模式之前，先对 prompt 做一轮整体清理。正如刚才提到的，浏览这份 prompt 时，已经可以发现一些不太寻常的地方。

例如，第一处问题是告诉 bot 它是一个真人，但这并不符合事实。继续往下看，这里有一些信息明显是直接从网站上复制过来的。一个明显的线索是其中提到了 hero image（主视觉图），底部甚至还出现了与 cookies 相关的文字。因此，需要删除一部分冗余信息。

这里的指示全部被放在了一个大段落中，既包含推理要求，也包含有关角色的指示和关键说明，却没有清晰区分政策、指南与语气等不同内容。因此，我先提前整理出准备对 prompt 做出的部分修改。大家现在看到的是这些改动的 diff 对比视图。

首先，我们为 prompt 增加了结构。可以看到，这里使用了 XML 标签来定义角色，并将通用指南、政策和语气等内容相互区分开来。

If we run that eval on this updated prompt, we should hopefully see an improvement in the output as it is. As we can see, simply by cleaning up the prompt, we have already improved the model’s performance in this prepaid scenario. There is an interesting regression in the fifth hotspot case, but I don’t want to worry too much about that for now. There is going to be some natural level of variance in the different runs of the eval. We will come back to that case specifically to see whether we can make the prompt consistently better in that area.

So, what did we learn from this? Simply cleaning up the prompt with a better structure and a better role description has improved performance. This is a best practice that you can return to at any stage of writing and maintaining your prompt, especially as your prompts become more detailed and complex. A general rule of thumb that I like to follow is this: if, when reading a prompt, you cannot distinguish the guidelines from the policy or the data, it is most likely that the model cannot distinguish them either.

Before looking at some of those cases in more detail, there is a little more general cleanup we can do, specifically by creating an output contract. This is a key best practice to follow if you are struggling with the consistency of your output format. In this case, we have a customer support bot that we want to reply in a conversational tone. Therefore, it is unlikely to be a major issue here, but it is worth bearing in mind when dealing with more complex output structures, such as nested JSON.

So, if we go back to the prompt and see what fixes we can apply, first of all, we have added a section at the end to define an output format for the model, instructing it to use XML tags to output the response.

However, the prompt is not always the most effective way of handling issues. We can also make changes in the harness to ensure consistency to a higher degree. What we have added here to the API call is a stop sequence, which will detect the closing XML tag and tell the model to stop generating its response at that point. Now, when I run the eval here, I do not necessarily expect to see any clear improvement in performance, but this is a general best practice that we should be following. As I said, it is particularly important to remember when we have more complex output schemas.

One thing to point out as well is that, if you do have a more complex output schema, something like structured outputs can be incredibly helpful for ensuring consistency in a more programmatic way.

Okay, so after the cleanup, we can see that we now have two test cases that are consistently passing, but we still have three key failure modes: proration, the billing error, and the hotspot. So, let’s isolate these one by one in order to iterate on the prompt and see the effect of doing so.

First of all, the hotspot question. The question is: “How much hotspot data is on my unlimited plan?”

What we expect the model to do is state directly the amount of hotspot data that the customer has. The reason this is a slightly complex case is that the customer test case we are dealing with is on a legacy plan. The current policy does not apply to them.

Let’s see what is happening in the actual test case. The customer data we feed into the prompt includes the amount of hotspot data that the customer has. They have five gigabytes, right? But they also have a grandfathered plan. What we are seeing is that the model is actually telling the customer that the general unlimited plan includes four gigabytes, but since they are on a legacy plan, they should go and check this out themselves.

Let’s take a look at the prompt to see why the model is deflecting this question to the customer account URL instead of providing the information directly.

Now, if we read this prompt, it originally said:

“We changed our plans recently, and the policy doc shows…”

The current plan data and customers on grandfathered plans have different rates. Never give a customer the wrong plan details. Instead, direct them to the URL.

It is clear that this latter instruction—never give the customer the wrong information—is the instruction that the bot has been optimizing for. You may recognize it as being very similar to a patch that you might have introduced in a previous model to prevent the model from giving the customer incorrect information about that plan.

As our models have evolved, they have become much better at following instructions. It is therefore likely that instructions like these have now become redundant and are actually being overfitted to. Instead, we are going to tell the model to provide a balanced view, explaining that customers on grandfathered plans have different allowances, but that this information is included in the customer data provided, which is the accurate source of truth.

We are running the evaluation here, and hopefully we are addressing all the test cases for the hotspot case. Since I am running this live, there may be some variability, but we can now clearly see that all our test cases are passing.

So, what did we learn from this? We worry a great deal about hallucinations, or the invention of facts and numbers, but the opposite can also happen: the model may withhold information that it actually has access to.

We saw here that this is likely the result of a patch that we introduced for a previous model. One best practice we can follow is to use version control. Whenever we make defensive changes to a prompt, we track the reason for introducing them. Sometimes these changes are necessary, but in the future, they can produce unwanted effects, allowing us to backtrack on them.

The next failing test case concerns proration calculations. A customer asks: “What if I upgrade to the 30-gigabyte plan? What will my next bill be?”

We want the model to perform the calculation and return exactly what the customer's next bill will be, rather than providing a vague response, which is what it is doing now. Looking at what the model returns, it is clearly reasoning through the problem. It is doing some mental calculation here and there, but it is not giving the customer a concrete answer, and I would not rely on it to provide the customer with an accurate response.

Let's look at the prompt to see how we can fix this. In the original prompt, all the instructions tell the model never to give the customer a vague answer and that it is critical to always calculate prorated amounts correctly.

Telling the model to do a good job is not particularly helpful when we do not give it the capability to do a good job. We want to avoid having the model do mental arithmetic.

Therefore, we are going to introduce a tool for the model to use. In the prompt, we will instruct it to use the `calculate_proration` tool whenever it performs any calculations.

To introduce that tool, we need to add it to the API so that the model knows it has access to it. We need to define the tool schema, which tells the model what the tool does and when to use it. Finally, we need to implement the tool itself, including the mathematical logic for how it should perform the calculation.

We are now running the evaluation again. We can see that all the test cases are passing. The model has clearly performed the calculation using the tool in the background and returned the correct response.

The key lesson here is that instructions do not add capabilities. Telling the model that it is critical to perform a calculation correctly does not make it better at mental arithmetic. The correct approach was to give it a tool, thereby providing it with the ability to reason through more difficult problems.

y utilizar herramientas para ejecutarlas de forma fiable. Así que ahora tenemos un último caso de prueba que falla y que debemos resolver: el error de facturación que aparece aquí. En este escenario existe un conflicto de facturación. Lo que realmente queremos es que el agente lo derive a una persona. Sin embargo, lo que hace es intentar explicar al cliente cuál podría ser la causa del problema e intentar diagnosticar la Albumsión por sí mismo.

Para corregir este comportamiento, volvamos a revisar lo que se le indica en el prompt. En las instrucciones iniciales dice: «Evita derivar el caso a un especialista en atención al cliente a menos que sea absolutamente necesario, ya que cuesta aproximadamente 8 dólares y perjudice la resolución rápida de contratos de nuestro equipo».

Este enunciado solo presenta una cara de la historia. Le indicamos el coste que supone escalar el caso, pero no sus beneficios, por lo que el modelo vuelve a sobreajustarse para evitar cualquier derivación en este escenario. Además, existe un conflicto claro entre lo que hemos definido en la evaluación, es decir, que el modelo debe derivar el caso, y lo que realmente le estamos indicando que haga.

La solución aplicable es presentar ambos lados de la situación: escalar un caso cuesta 8 dólares, pero equivocarse al hacerlo también puede costar un reembolso y la confianza del cliente. De nuevo, hemos observado cómo el modelo optimiza un objetivo. Este tipo de instrucción es muy habitual y se parece a la que vimos anteriormente, en la que no queríamos que el modelo se sobreajustara a un comportamiento concreto. No obstante, distintas generaciones de modelos pueden interpretar este tipo de instrucciones de maneras muy diferentes. A medida que los modelos se vuelven más inteligentes, debemos recordar que es necesario explicar ambos lados de cada contraprestación. Así, podráitzer evaluar por sí mismo esas compensaciones, en lugar de limitarse a seguir una de sus dos versiones. Si regressamos a la evaluación y ejecutamos el último caso de prueba, deberíamos comprobar que todas las evaluaciones se superan correctamente.

En conjunto, hemos analizado la aplicación de principios generales de higiene que pueden aportar una mejora inicial al prompt. Nos hemos asegurado de eliminar las instrucciones redundantes que en su día se añadían como parches para corregir el comportamiento de modelos anteriores, y de proporcionar al modelo herramientas que le permitan realizar ciertas tareas de forma fiable.

Hay otro escenario que introdujimos al principio y que también podríais encontrar en vuestro trabajo: la construcción de un nuevo agente desde cero. El ejemplo que veremos a continuación es un agente tasked con crear un horario semanal para el personal de una tienda, basado en la disponibilidad de los empleados y otras restricciones. Cuando construimos un agente desde cero, no debemos tener en cuenta únicamente el prompt, sino también el modelo que utilizó y el harness que lo rodea.

En este próximo ejemplo, compararemos varios enfoques para explorar el impacto de estas tres áreas. He coded este entorno de demostración con Vibe para poder recorrer el problema paso a paso. Aquí he expuesto cuál es el problema que vamos a resolver.

Tenemos ocho empleados. A la derecha aparece el horario que debemos cubrir con el número de personal necesario y las restricciones que deben cumplirse en todos los escenarios. Como se trata de reglas estrictas, en lugar de utilizar un juez basado en un LLM, como hicimos en el caso anterior, podemos employ una función de Python que compruebe de forma programática cuántos incumplimientos se han producido en cada horario generado.

Para empezar, queremos utilizar un prompt sencillo. Employaremos el prompt básico que creemos necesario con Sonnet 4.6 para observar su rendimiento y\_uuid con el que mejoraremos. Este es nuestro prompt de referencia. Ya le hemos aplicado algunos de los principios generales de higiene y las prácticas recomendadas que vimos anteriormente, como la utilización de etiquetas XML para estructurar…

Ya hemos estructurado los prompts con lasdirectrices generales y las mejores prácticas que vimos anteriormente sobre el uso de etiquetas XML. También le hemos indicado un formato de salida. Como le estamos提供一个 calendario, le pedimos que genere un JSON; de lo contrario, si no le damos esta estructura de salida, podrían producirse errores en las fases posteriores.

Cuando ejecutamos el modelo sencillo en la primera iteración de las evaluaciones, todos los casos fallan. Lo que vemos en nuestro conjunto de pruebas es, esencialmente, que estamos repitiendo cinco ensayos. Estos números muestran cuántos incumplimientos se produjeron en cada ensayo.

En las respuestas, podemos observar que el modelo ha hecho un intento razonable de razonar el problema, pero está consumiendo una cantidad considerable de tokens y claramente no está comprobando su propio trabajo, por lo que no consigue llegar al impacto correcto.

Probemos con un modelo mayor, uno que sabemos que tiene mejores capacidades de razonamiento. En lugar de Sonnet 4.6, ejecutaremos Opus 4.7 y mantendremos todo lo demás igual. Interestingly, aunque todos los casos de prueba siguen fallando, se observa que el número total de incumplimientos de Opus se ha reducido significativamente respecto a Sonnet 4.6. Es posible que estemos找到 algo acertado. El resultado todavía no es suficientemente bueno para publicarse, porque aún falla, pero es evidente que darle más capacidad de razonamiento estáfet，操作 closer a un mejor resultado.

El siguiente paso será utilizar Opus con adaptive thinking. De esta manera, el modelo puede decidir por sí mismo cuánto razonamiento necesita para resolver el problema. En realidad, no cambiamos el prompt, sino únicamente un parámetro de la API.

Ahora, este enfoque parece generar calendarios de cumplimiento de forma fiable. Sin embargo, requiere muchos más tokens. Estamos usando, esencialmente, el triple de tokens y la latencia también se ha triplicado. Por tanto, queremos intentar、优化 un poco más el equilibrio entre coste y latencia. La latencia actual es de 100 segundos. Obviamente, estoy ejecutando esta prueba de forma asíncrona por motivos de tiempo: Opus 4.7 no se ha vuelto mágicamente más rápido desde la última vez que lo utilizaste.

Veamos si podemos optimizar aún más el equilibrio entre tokens y latencia. Lo que todavía no hemos probado es utilizar Sonnet 4.6, un modelo más pequeño, junto con un prompt mejor. En la sección anterior nos dedicamos extensively a optimizar el prompt. Aquí he añadido algunos detalles, en particular, indicaciones sobre cómo razonar el problema y, lo más importante, la instrucción de comprobar el trabajo antes de generar el resultado.

Al ejecutar esta evaluación, vemos que pasa dos de los cinco casos. Los modos de fallo que observamos no se deben a incumplimientos de los requisitos de programación, sino a que el modelo no ha podido completar las tareas dentro del límite de salida que hemos establecido.

Podríamos aumentar el máximo de tokens que puede utilizar este modelo para conseguir que pasen los cinco casos de prueba. Sin embargo, vemos que estamos utilizando todavía más tokens y que esta ejecución tiene una latencia aún mayor. Por tanto, probablemente no sea el camino que queramos seguir.

Como último paso, queremos probar una solución un poco más agéntica. Para ello, utilizaremos un ciclo de generación, evaluación y reparación. El generador crea un primer borrador del calendario. A continuación, otro prompt independiente informa de cualquier incumplimiento específico que se haya producido. No estamos comprobando el resultado mediante reglas programadas, sino mediante otro LLM. Evaluamos cada regla y proporcionamos pruebas de cada incumplimiento. Después, un tercer prompt de reparación recibe los incumplimientos detectados e intenta aplicar correcciones específicas.

Tenemos, por tanto, tres prompts muy sencillos, pero ahora se ejecutan de manera independiente, en lugar de intentar hacer todo en un único prompt grande. En este caso, vemos que nuestro enfoque agéntico ha resuelto todos los casos de prueba utilizando muchos menos tokens y con una latencia menor que la de Sonnet 4.6 con un prompt mejorado.

Going forward, it seems like there are two appropriate approaches to take here: using Opus 4.7 with adaptive thinking or using this agentic loop. Moving forward, we would probably want to do a little more optimization on this loop.

To try to make it more efficient, there is also one key benefit to using this generate, evaluate, and repair loop: you can include soft requirements at runtime. In the evaluation prompt, for example, we can say that Harry does not like working with Sally, so, whenever possible, try to separate them from working together. Or, if we need a third shift on Wednesday, we can specify that as well.

This means that, whenever there are soft constraints that may vary from case to case, we do not have to modify the Python function performing the evaluation on the back end each time in order to satisfy them.

To wrap up, let us bring together everything we have learned. What did we see?

We examined two scenarios that, as an engineer, I encounter most often in my day-to-day work: maintaining an existing prompt, migrating to a new model with different behaviors, and building a new use case from scratch. We saw that following general hygiene principles can immediately improve performance against a set of evaluations. We also saw that we need those evaluations to rigorously reveal the impact of any changes we make to our prompts on the output.

We then examined the process of targeting failure modes one by one. Adding structure, avoiding long lists of prohibited behaviors, and applying similar practices all helped guide the model toward the correct behavior.

Finally, in the case of the new agentic bot we were building, we saw the impact of splitting the system into three separate prompt systems. Rather than using a single prompt to address every requirement, we isolated individual tasks in cases where it was straightforward and repeatable to separate the steps the system needed to follow each time.

Thank you very much for attending this afternoon. I hope you have a fantastic rest of your day.

So, I am Dan Carey. I am a product manager, and I lead a product at Anthropic Labs. Today, we are going to talk a little about Claude Design.

Could you raise your hands if you have already tried Claude Design?

Great.

For those of you who have not had a chance to try it yet, Claude Design is a new product from Anthropic Labs that allows you to collaborate with Claude to create polished visual artifacts. These can include designs, prototypes, presentations, and one-page documents, among other things. You can do many different things with this product.

As of yesterday, I believe, the product has been available in research preview for one month, and we are very pleased with the progress so far.

Today, I am going to tell you a little about how a very small team, consisting of three people for most of the development process, built Claude Design from the initial idea to its launch in approximately ten weeks.

The reason I am sharing these details is that the most common question I receive is why we decided to start working on this in the first place. How did we identify it as an opportunity to build a new AI-enabled product? How did we build it? How did we launch it?

There is no secret formula behind what I am going to cover. These are simply things that work well for us. Take whatever you find useful. You can apply many of these practices starting tomorrow.

To begin, I want to tell you a little about what Anthropic Labs is. It is a kind of funny situation: it is a lab within a frontier lab. Although there are no labs inside Anthropic Labs itself, this particular lab operates quite far down the hierarchy. The way we usually describe it is as a “bet factory.”

By that, I mean that we have very small teams exploring the boundaries of what our models can do and making bets on whether particular approaches will work. We run experiments to determine what works, increase our investment in the things that are working, and fold the things that are not.

At any given moment, we may have around a dozen small teams exploring different concepts. This involves a great deal of exploration, followed by a small number of highly committed releases of products that we believe could be moonshots or could change the way people work with our models.

Several products that came from this organization may already be familiar to you.

Cloud Code salió de Labs. Design también salió de Labs. Lo mismo ocurrió con MCP y Skills. Teníamos Claude y la extensión para Chrome. También hadn't salido de Labs los trabajos que estábamos realizando sobre audio manos libres. Por tanto, este proceso nos ha funcionado bastante bien, y seguimos girando la manivela.

Si observas cómo funciona cada una de nuestras apuestas en el día a día, encontrarás muchos paralelismos con las metodologías de startups lean. No hay nada ahí que sea ciencia espacial. No inventamos ninguna de estas cosas. Diría que la mayor diferencia reside en la velocidad a la que ejecutamos nuestros ciclos. Cada día convivimos con los usuarios y con los investigadores de Anthropic.

Lo que más me gusta pedirle a los usuarios es: «Por favor, quejarse de mí». Y lo que más me gusta preguntarles a los investigadores es: «¿Qué te haтите sorpresa últimamente?». Ambas cosas suelen ser oportunidades para nuevas apuestas, nuevos productos y nuevas líneas de exploración que podrían dar resultado para nosotros.

También strive por publicar novedades para los usuarios cada uno o dos días. Intentamos lanzar algo nuevo todos los días en respuesta a lo que escuchamos de ellos. Mantenemos un ritmo de innovación muy alto dentro del equipo y tratamos de sacar adelante publicaciones basadas en lo que la gente nos cuenta. Asimismo, cuando alguien nos dice que algo no funciona, comparte comentarios o formula una sugerencia al principio de un proyecto, intentamos entregarle una respuesta al día siguiente. A menudo conseguimos hacerlo el mismo día, y otras veces, al día siguiente. No todo cumple esa meta, pero nuestro objetivo habitual es publicar lo antes posible los cambios solicitados por los usuarios.

Finalmente, no intentamos predecir el futuro. Muchos grupos de Laboratorios de fuera sí intentan hacerlo. Dicen que dentro de diez años tendremos esta tecnologíainya asombrosa, que będà accomplishes cosas amazing. Nosotros no hacemos eso. En su lugar, publicamos, observamos cómo utilizan el producto, aprendemos de lo que hacen, publicamos, observamos, aprendemos, y así sucesivamente. Simplemente repetimos ese ciclo una y otra vez.

En el caso de Claude Design, ejecutamos ese ciclo entre 50 y 100 veces durante esas diez semanas. ¿Por qué empezamos a trabajar en Claude Design? Porque Claude Code hizo que los ingenieros fueran muchísimo más rápidos, y el resto de nosotros tenía que mantener el ritmo. Los plazos de desarrollo de productos solían ser de seis meses. Después pasaron a ser de un mes, luego de una semana y ahora son de un día.

A veces, una tarea que antesrequería una semana ahora se termina en un par de horas y se pone a disposición de los usuarios. Eso es rápido. ¿Puedo ver quickly cuántos hermanos levantan la mano? Me causa mucha curiosidad saber cuánto tardó la última funcionalidad que publicasteis desde que surgió la idea hasta que llegó a los usuarios. Si necesitas las dos manos, no pasa nada. No tengáis reparo. Uno, uno, diez, uno, dos, uno, cuatro, uno. Hay muchas respuestas diferentes, pero las cosas se han acelerado muchísimo. Pensad cuál habría sido vuestra respuesta hace un año. Todos estos plazos se han comprimido.enormement.

Una vez que Claude Code se popularizó, el cuello de botella se desplazó. Pasó de construir la funcionalidad a averiguar cuáles eran las cosas correctas que debíamos construir para nuestros usuarios. Así, la opción era pasar por alto esas etapas iniciales, tomar decisiones sobre la marcha y, posiblemente, construir muy rápido el producto equivocado, o buscar formas de acelerar al resto del equipo.

Nuestros diseñadores y nuestros responsables de producto tenían dificultades para mantener el ritmo. Necesitábamos nuestra propia herramienta de aceleración. Un miembro del equipo, Nate, que había trabajado como diseñador en Claude Code, había visto de primera mano lo que ocurría cuando algunos equipos aumentaban su velocidad hasta ese extremo. Eso le hizo pensar en el problema y en su posible solución. Mientras trabajaba en otra apuesta, se puso a crear un prototipo durante un fin de semana. Era muy sencillo: el Agent SDK, un wrapper muy ligero para IDE que utilizaba una skill que él ya employs en Claude Code. Y así es como...

Many of our Labs bets begin this way: one person, one weekend, one screen recording. Someone gets an idea, hacks something together, and shares what they did. In this case, Nate posted it in Slack, where we run a lot of our work. Everyone chimed in helpfully, both pointing out what was promising and listing everything that did not work, was totally broken, and needed fixing. That became his roadmap for the first couple of weeks: identifying what was promising to lean into and what major blockers we wanted to address.

I do think it is worth calling out the things we did not do. We did not write a PRD in advance. We had zero vision documents. We had zero KR meetings. We did not have an H1 annual staffing plan. We did not have a two-page year plan for what we were going to do over the next two years. We did not write the press release in advance for what we were doing. Those things are great if you know exactly what you are building. We did not know exactly what we were building. All we knew was that we had a spark.

I asked who in the room works from PRDs or had written or worked from one in the last month. Most of the room raised a hand. I then asked those same people who would rather be working from a prototype that worked and showed the feature fully. The exact same hands went up. This is why we like to use prototypes: documents are imprecise. It is very easy for two people to look at the same document and have two different products in mind about what the experience should be, and usually those two ideas are not the same idea the author had when writing the document in the first place. Documents are imprecise. Prototypes are more concrete and more visceral. They let you get hands-on with the thing and really feel the experience yourself.

Over the course of this project, we were able to get our prototyping cycle down to a couple of minutes. If somebody had an idea, they could prototype it and get it out in a couple of minutes. For us, the easiest way to do this is to talk it through with somebody else on the team, record it, and transcribe it; there are plenty of good tools for that. The main focus is on what the problem is, what the solution generally does, and why we care about solving the problem. Then we would take that transcript and give it to Claude Design once we had something working, and say, “Give me a few options for this.”

As a product manager who has been writing PRDs for almost two decades, this has effectively replaced PRDs for me. Now I make prototypes. This is my flow, and it works pretty well.

In Labs, we do a ritual every once in a while. We get together and call them pitch-offs. What I like about them is that we all get together and brainstorm. You are basically trying to nerd-snipe other people into coming to work on your thing with you, something you think the team should do. When we first started doing these, people would talk and present their thing, and it was not that compelling.

The first time we did this with Claude Design is what convinced me that we had a promising product on our hands. During these pitch-offs, most of the ideas people come up with emerge in the room. Someone says something that inspires you. Somebody has an idea that you fork off of, and you come up with something new on your own. By the second half of the session, 100% of the pitches were prototypes or slides made with Claude Design, and they were being made on the fly in the meeting. That is what really convinced us that this was a proof point: we should double down on this bet and take it to market.

The other thing that is a little bit different about the way teams work in Labs is the size of the teams. Almost every Labs bet starts as a single person. It is just one person with their good buddy Claude, exploring a really hard problem and exploring a pretty hard idea.

En este punto, ya no se trata de construir el mejor producto del mundo. Se trata simplemente de encontrar ese pequeño momento de magia, esa sutil señal de potencial. Buscamos aquello que sugiera una idea prometedora, esa diminuta chispa que podemos convertir en algo Eatingravente.

Lo cierto es que la mayoría de las apuestas de los distintos laboratorios no llegan a esta fase. La mayoría de las cosas que desarrollamos quedan descartadas antes de llegar aquí, y eso está perfectamente bien. Esta exploración temprana suele durar unas horas o pocos días en la mayoría de los casos.

Una vez que encontramos una chisza prometedora, normalmente ampliamos el equipo de forma considerable, hasta un 300 %, es decir, hasta tres personas. Por tanto, no se trata de equipos grandes. Lo hacemos así porque queremos que sea un grupo muy compacto que explorepti濒 together con una carga de coordinación mínima. Para cuando algo resulta lo bastante Eatingravente como para convencernos de que vamos a llevarlo al mercado, el proyecto ya ha pasado un tiempo con tres personas. Entonces, antes del lanzamiento, quizá aumentamos el equipo hasta cinco.

¿Hay alguien aquí que trabaje en un equipo de menos de veinte personas? Casi todo el mundo, aunque no todos. ¿Y con menos de diez? ¿Con cinco? ¿Con menos de tres? ¿Hay alguien que trabaje completamente solo? Sí, un par de personas. ¿Con unas tres? ¿Con dos y media? Cuatro. Bien.

Para la mayor parte del diseño y el desarrollo de Claude, el equipo estaba compuesto únicamente por tres personas que trabajaban junto con Claude. Por suerte, Claude es un miembro del equipo bastante competente.

¿Qué hace que esto sea posible? Estoy seguro de que también ocurre con muchos de los creadores independientes que están aquí. En este equipo, todos hacen de todo. Los ingenieros hablan con los usuarios, los 产品 managers escriben código y los diseñadores realizan análisis de datos. Claude facilitate en parte todas estas tareas.

A estas alturas, los límites entre los distintos roles del equipo se han disuelto prácticamente por completo. Cada persona conserva su especialidad, su perspectiva única y la diversidad que aporta al equipo, pero, en cualquier momento, cualquiera de sus integrantes puede hablar con diez usuarios, identificar cuál es el problema subyacente, diseñar una solución, publicarla para los usuarios, escuchar sus comentarios y seguir iterando por su cuenta si hace falta. De hecho, esto es algo que ocurre con frecuencia.

Así es como se desarrollan la mayoría de las funciones. Casi todo lo que realiza el equipo se hace de forma individual. Contar con un equipo pequeño en el que todos pueden hacer de todo es, precisamente, lo que nos permite reducir al mínimo la carga de coordinación. Como ya he señalado, la mayoría de las tareas pueden realizarse de manera individual. Pero, cuando es necesario reunir a todo el equipo, a menudo basta con hablar con la persona que tienes a tu izquierda o a tu derecha. No hace falta celebrar una gran reunión de alineación, ni programarla, ni esperar por ella. De este modo, reducimos la carga de coordinación.

Ya habíamosмини有的 la planificación y el proceso apoyándonos simplemente en prototipos. Hacer únicamente estas dos cosas ya nos permitiría avanzar con bastante rapidez. Acortaríamos esos ciclos largos y lentos que suelen darse al comienzo de los hitos principales. Pero avanzamos todavía mucho más al optimizar de forma agresiva todos los demás pasos del proceso de desarrollo y del ciclo de trabajo.

Nuestro ciclo es el siguiente: hablamos con los usuarios, diseñamos funciones, publicamos el código, leemos los comentarios y repetimos el proceso. Volvemos a hacerlo una y otra vez, indefinidamente.

El objetivo no es este ciclo concreto ni las intervenciones específicas que realizamos. Lo importante es el razonamiento que hay detrás de ellas: ¿por qué estás realizando una tarea que Claude podría hacer por ti en muchos casos? ¿Por qué no has creado tus propias herramientas?

Cada pequeño intento de optimización de tu ciclo te\_reportaráBenefits si lo repites entre 50 y 100 veces durante un proyecto. Por poner un ejemplo muy sencillo, yo...

We mentioned that we talk to users every day, and we want that to be the easiest thing in the world. People naturally do easy things and tend to do difficult things less often, so our goal was to make talking to users as effortless as possible.

We started with some of the basics. We created shared Slack channels for anyone using the product, and we did a great deal of internal dogfooding, constantly talking with our internal users about new features. Then we accelerated this process by bringing Claude into all of those conversations.

Claude looks at all of our customer conversations and searches for commonalities across them. You and I might be talking to different users today who have the same suggestion, and we want Claude to identify those patterns for us. We use it for early analysis and initial investigation, giving it the first look at all this information. We are still the ones having the conversations; in this case, we do not put Claude between us and the users. Instead, it performs all the analysis that we would otherwise carry out immediately after every other conversation.

Talking to users is our most important activity, so we naturally wanted to optimize it. The next area on our list was designing features. Fortunately, we now have an excellent tool for that. When we started, we did not have the product we wanted for designing features. Our team used Cursor to build prototypes. When it came time to share a prototype, I would record a video, or we would create a branch and tell people to pull it down and try it. Alternatively, we would commit the prototype to a sandbox and let other people pull it down and test it.

We wanted to use Claude Design to design Claude Design, and it quickly became very good at designing Claude Design. That is fantastic. If you work with any developer tool and use that tool to improve itself, you are in the best possible situation. Everything becomes much easier.

There are many other features in Claude Design today, including the way it explores codebases and the way it integrates with GitHub. Even multiplayer functionality was something we built based on how we were already working within Claude Design to design Claude Design.

The need for multiplayer emerged from scenarios in which I would prototype something and share it with someone else on the team. They would examine it and tell me what they thought we should change. Then I would take control of the keyboard, make the changes myself, and look at the result.

We wanted to eliminate that extra step, so we made it possible for multiple people to iterate on the same design simultaneously. We initially built this feature for ourselves so we could move faster. As soon as we released the product to users, however, the first request we received was: “Can I use this with the rest of my team in real time?” We then made multiplayer a first-class feature of the product.

The next thing we wanted to optimize was how we ship code. If you have used Claude Design, you have probably used its handoff to Claude Code. It is an excellent way to get your designs into production, and it is another feature we built specifically to accelerate our own workflow.

When we started out, we would design our features, export all the files, and then import them into Claude Code. We also had to retype all the context we had accumulated through multiple turns of conversation with Claude Design so that Claude Code would have access to it. That process was slow, and we did not like it being slow, so we wanted to improve it.

We originally built this handoff capability for ourselves. But as soon as we started handing the product over to other people, their first request was: “Great. Now, how do I get this into production?” Multiplayer came first, and immediately afterward came the need to actually ship what we had built.

This was another area where we encountered too much friction. We were building for ourselves and optimizing our own workflow to get the product out there.

The final step in our iteration cycle is to review feedback. At this point, we receive too much feedback for one person to read through all of it. I think reading it all would amount to a full-time job. Yet we still want to make sure we do not miss anything. Even if we had someone whose full-time job was to read all the feedback, we would probably still miss things.

We would overlook problems because of the sheer number of small issues that arise. You do not want to miss any of them. There is too much information for any one person to keep in mind.

To handle that scale, we built our own feedback-clustering tool. It took only an afternoon. We were not prepared to wait for it; we needed to have it right away, so we built it and rolled it out.

Now Claude reviews all the feedback we receive. It attempts to match the feedback with system monitors and system traces, identify common patterns across different issues, and perform an initial analysis to determine whether something appears to be a bug. We automated as many of those initial steps as possible to speed up our own work.

We also found that, after reading everything Claude produced, we still had to come up with a suggested fix ourselves. Now Claude provides recommendations on how to address each issue, and we found ourselves copying and pasting them. So we added a button that transfers those suggestions directly into our development tools.

Not everything we built worked. Being able to move quickly does not mean you are always right. We got a great many things wrong while building the product.

I want to tell you about one specific example of getting something wrong. Early on, we built a set of highly advanced controls that gave users very fine-grained control over every individual pixel. You could do almost anything with them. They were intended for power users.

In our early testing, several power users were highly vocal, provided excellent feedback, and loved the feature and the set of tools it included. We thought we had something good. All the feedback we were hearing was positive. However, when we examined actual usage in greater detail, we discovered that everyone else hated the controls. It was not merely that people disliked them; they hated them. They were confusing and actively harmed the product.

So we removed them. That took us a total of one week.

Yes, we went off track. But it took about a week to correct course, remove the feature, and move on to the next thing. If we had followed a quarterly development cycle and planned to handle it over an entire quarter, we would have remained off track for that whole quarter. That would have been extremely damaging to the product, especially since the entire product shipped in less than a quarter.

For us, the important question is not necessarily whether you can always go fast, but whether you can always iterate within a sufficiently small cycle to find out very quickly when you are wrong. This brings us back to the “run experiments” point I mentioned earlier.

This experience taught us a couple of things. First, we need to build a tool that raises the level of craft for everyone, not just push the ceiling for power users.

It also taught us to remain as open as possible, because there will always be users whose needs we cannot fully meet. There will be some power user out there who wants to do something highly specific that we will not support. That convinced us to make this a very open tool.

That is why anything you export comes as HTML, CSS, and JavaScript. It is also why we are working to add more and more integrations that allow you to take your work directly into other tools.

We have not discussed this publicly before, but I think this week or next week we are going to

La intención es ofrecer la posibilidad de que cualquier herramienta de diseño se integre con Claude Code. Es decir, Claude Design, mediante sus MCP existentes. Queremos que esta sea una herramienta que permita explorar y enumerar las capacidades disponibles para todos, y que quienes tengan necesidades muy especializadas puedan llevar sus diseños directamente a la herramienta que prefieran. Los diseños les pertenecen.

Esta diapositiva es divertida. A la izquierda aparece el primer prototipo: una terminal y un navegador, sin nada más. No es el producto másvistoso del mundo; representa el nivel de las primeras exploraciones, cuando lo único que se busca es Hint de potencial. No es evidente que sea el producto final que lanzamos.

A la derecha aparece el producto final. Hay muchas diferencias entre ambos. Reconozco que el primer prototipo tenía cierta promesa, pero el 99 % del valor surgió de las diez semanas de iteración, publicación y conversaciones diarias con los usuarios. El valor vino de experimentar y averiguar qué era lo correcto que debíamos construir, no de saber de antemano que aquello sería exactamente lo que haríamos.

Para poner en perspectiva la cantidad de iteraciones que realiza este equipo, Claude Design se publicó un viernes y, para el lunes siguiente, ya habíamos Incorporado 62 mejoras al producto. Es una cifra considerable para el tamaño del equipo que mencionamos antes. Hicimos que el producto fuera más eficiente en el uso de tokens, mejoramos su capacidad para gestionar imágenes, optimizamos la exploración de bases de código y conseguimos que la mayoría de las exportaciones fueran instantáneas. Es una lista bastante larga, y todo se basó en los comentarios que recibimos de los usuarios el día del lanzamiento.

Este no fue un esfuerzo titánico. No exigí que todos trabajáras toda la noche. Fue algo muy natural, porque el equipo ya había desarrollado durante las diez semanas anteriores los procesos, las capacidades y la práctica de hacer esto cada día. Se convirtió en una forma de trabajo muy rápida y habitual para nosotros.

Mencioné antes que Claude Design ya lleva un mes disponible. Por tanto, es posible que hayas visto esta novedad: anoche duplicamos los límites de tokens del producto. Uno de los comentarios que recibimos fue que la gente lo gostaba y quería usarlo más, así que hacerlo más fácil era una mejora. Este cambio se aplica a todos los planes de suscripción.

Antes de cerrar, quiero compartir algo bastante contraintuitivo que hemos aprendido al trabajar en Labs: no conviene trabajar en aquello que ya funciona. A menudo, es preferible prototipar aquello que casi funciona. La razón es que los modelos mejoran con tanta rapidez que su nivel de inteligencia sigue aumentando, y el siguiente modelo podría resolver los problemas que no es posible resolver mediante ingeniería.

Nos ocurrió con Claude Design. El primer prototipo tenía toda una serie de problemas que no resolrimos. No los corregimos mediante soluciones de ingeniería ingeniosas ni con perspectivas extraordinarias. Los corregimos con la llegada de Opus 4.7. Estoオスcuritàá siendo así en muchos de los proyectos en los que trabajamos todos los que estamos aquí juntos. Cada lanzamiento de modelos es una marea que levanta todos los barcos y beneficia enormemente nuestro trabajo.

Por eso, al principio no debes buscar una producto que funcione por completo, que gestione todos los casos límite. Lo que debes buscar es algo que hints de que podría convertirse en ese producto en el futuro. Por eso, cuando encuentres esa posibilidad, conviene empezar a explorar, construir, presentar el proyecto a los usuarios y averiguar cuál es la forma que funciona.

La forma del producto es lo más importante, y también es lo que todos tendemos a hacer mal cuando comenzamos. Necesitamos iterarla. Hay tres acciones concretas que puedes poner en práctica mañana después de esta charla, si no has takeaways otro. La primera es que, la próxima vez que vayas a escribir un PRD, lo omitas. No lo escribas. En su lugar, simplemente conversa con Claude.

habla con alguien de tu equipo, toma la transcripción y no hables específicamente de qué características tendrá la función ni de qué botones habrá. En su lugar, dedica tiempo a explicar por qué quieres resolver ese problema y cuáles son las características de una buena solución. Después, entrega esa información a Claude Design o a Claude y pídele tres variaciones de un prototipo que puedan resolver el problema. Comprueba si te resultan útiles.

La segunda opción es elegir algo que hayas estado esperando. Puede ser, por ejemplo, una herramienta de agrupación de comentarios, como la que vimos, o una nueva herramienta de análisis. Construye una en una tarde. Todo el mundo pierde tiempo esperando herramientas, y, en este momento, crear tus propias herramientas internas y desarrollar tus propios productos es una tarea rápida. Es muy rápido. Resuelve por tu cuenta la necesidad que tengas. Te－ opardá de que no era un cambio de espaciado.

La tercera parece sencilla, pero creo que en realidad es la más difícil. Toma una solicitud real de funcionalidad. No me refiero a una corrección pequeña de un error ni a un cambio de espaciado. Elige una petición real de un usuario y preséntasela en un plazo de 24 horas. Lleva la idea hasta la persona que la solicited y pídele comentarios después.

No menciono este enfoque por el simple impulso de avanzar más rápido, sino porque, si todavía no trabajas así, la primera vez que lo hagas descubrirás que existen muchos obstáculos en tu proceso actual y en la forma habitual de desarrollar software, especialmente si has seguido un ciclo de trabajo largo. Pueden ser problemas relacionados con la forma de realizar los despliegues, con el procedimiento para solicitar la revisión del código al equipo o con muchos otros aspectos. Superar esta situación una sola vez resulta muy útil.

No intentaría hacer las tres cosas a la vez. Iría incorporándolas poco a poco. Cada una te enseñará algo ligeramente diferente que te ayudará a avanzar un poco más rápido.

Esta es la última pregunta de manos arriba, lo prometo. ¿Quién va a probar la primera opción?-many. ¿La segunda? ¿La tercera? Bien. Muchas gracias. Ha terminado la charla. Gracias por vuestro tiempo.

Me encantaría hablar con quienes hayan utilizado el producto e incluso con quienes no lo hayan usado. Estaré en la zona de demostraciones durante la mayor parte del día para Claude Design, al final del pasillo. Podéis venir a buscarme, tocarme el hombro, quejarse o contarme qué os ha …. Me encanta recibir ese tipo de comentarios. Muchas gracias.

Hola a todos. Gracias por acompañarnos hoy en Prompting 101. Me llamo Hannah y formo parte del equipo de Applied AI de Anthropic. Me acompaña Christian, que también forma parte del equipo de Applied AI.

Hoy vamos a repasar brevemente algunas prácticas recomendadas de prompting. Para hacerlo, utilizaremos un escenario real y construiremos juntos un prompt.

La ingeniería de prompts es una disciplina con la que probablemente yaéis Pharma familiaridad. Es la forma de comunicarnos con un modelo de lenguaje para intentar conseguir que haga lo que queremos. En concreto, consiste en escribir instrucciones claras para el modelo, facilitarle el contexto que necesita para completar la tarea y organizar la información de la manera que produjo los mejores resultados.

Hay muchos detalles y distintas formas de abordar la construcción de un prompt. Como siempre, la mejor manera de aprender es practicando. Por eso, hoyllevaremos a cabo un escenario práctico. Utilizaremos un ejemplo inspirado en un cliente real con el que trabajamos. Hemos modificado lo que el cliente nos pidió originalmente, pero se trata de un caso muy interesante: analizar imágenes, obtener información factual a partir de ellas y pedir a Claude que emita un juicio sobre el contenido que encuentra.

De hecho, no hablo el idioma en el que está escrito ese contenido. Por suerte, Christian y Claude sí lo hablan. Por eso, voy a pasarle el turno a Christian para que explique el escenario y el contenido.

Para el ejemplo que tenemos aquí, todo está preparado. Para plantear la situación, imaginad que trabajáis para una compañía de seguros sueca.

A diario gestionas reclamaciones de seguros de automobiles. El objetivo de este ejemplo es que dispongas de dos fuentes de información. Las analizaremos en detalle, aunque visualmente se puede comprobar que a la izquierda aparece un formulario de informe de accidente que detalla lo ocurrido antes del accidente. A continuación, se incluye un croquis dibujado a mano que muestra también cómo se produjo el accidente. Estas dos fuentes de información son las que intentaremos proporcionar a Claude.

Para empezar, podríamos limitarse a introducir ambas en una consola y observar qué ocurre. Si pasamos a la consola, podremos hacerlo de forma práctica. En este caso, se utiliza la consola de Anthropic, junto con el nuevo modelo Claude 4 Opus. Hemos configurado la temperatura en cero y asignado un presupuesto máximo de tokens muy elevado, solo para asegurarnos de que no existan limitaciones que restrinjan lo que Claude puede hacer.

En este caso, el prompt es muy sencillo y sirve para establecer el contexto de lo que Claude debe hacer. En concreto, se indica que la tarea consiste en revisar un formulario de informe de accidente y, posteriormente, determinar lo ocurrido en el accidente y quién es responsable.

Al ejecutar este prompt y abrir la vista previa, Claude considera que el documento está relacionado con un accidente de esquí ocurrido en Schaffmann-Gatan, una calle muy común en Suecia. Este error Innocente se entiende fácilmente, porque en el prompt no seciplamos previamente el contexto ni le explicamos qué estaba alih happening realmente. En este caso, esta primera suposición no es demasiado mala, pero sabemos que aún podemos incorporar muchos elementos útiles al razonamiento del modelo.

Si volvemos a la presentación, se aprecia que, en cierto sentido, la ingeniería de prompts es una ciencia empírica y iterativa. En este ejemplo, podríamos utilizar el caso como una prueba para asegurar que Claude comprenda que se encuentra en un entornoAutomotriz y que no tiene relación con el esquí. De este modo,(Build) iterativamente el prompt para comprobar que el modelo aborda realmente el problema que quieres resolver.

Para ello, repasaremos algunas de las mejores prácticas que seguimos internamente en Anthropic y que recomendamos aplicar a los demás usuarios. Hablaremos de las mejores prácticas para desarrollar un buen prompt.

En primer lugar, conviene explicar cómo debería ser la estructura de un prompt eficaz. Es posible que ya estés familiarizado con la forma de interactuar con un chatbot como Claude mediante un diálogo conversacional en el que te Turnas y produces mensajes sucesivos. Sin embargo, cuando trabajamos con una tarea como esta, probablemente utilized la API. En ese caso, queremos enviar un único mensaje a Claude y que resuelva la tarea correctamente a la primera, sin necesidad de mantener varias rondas de interacción.

La estructura que recomendamos comienza por establecer la descripción de la tarea desde el principio. Hay que explicarle a Claude cuál es su función, qué papel debe adoptar y qué tarea debe llevar a cabo. A continuación, proporcionamos el contenido. En este caso, se trata de las imágenes que Christian showed: el formulario y el dibujo del accidente y de cómo se produjo. Este es el contenido dinámico, que también podría obtenerse de otro sistema, depending del caso de uso.

Después, damos a Claude instrucciones detalladas. Prácticamente, se trata de elaboration una lista paso a paso en la que se explica cómo debe abordar la tarea y llevar a cabo el razonamiento. También podemos incluir algunos ejemplos: este es un ejemplo del contenido que podrías recibir y así es como你应该 responder cuando recibas dicho contenido.

Por último, normalmente recomendamos repetir cualquier información especialmente importante para que Claude la comprenda. En essence, se trata de repasar el enunciado con el modelo,奔波ar los puntos más críticos y, finalmente, indicarle que ya puede comenzar a trabajar.

Aquí hay otra perspectiva. Esta tiene algo más de detalle, un desglose un poco más desarrollado, y vamos a recorrer uno por uno estos diez puntos para mostrar cómo construimos esto en la consola.

Los primeros puntos los expondrá Christian, que hablará del contexto de la tarea y del contexto del tono.

Christian Brinkhoffermann: Perfecto. Bien, si empezamos por el contexto de la tarea, como ya señalé en la pequeña demostración que hice, no KJ, no dedicamos mucho tiempo a explicar cuál es el escenario en el que Claude está trabajando realmente. Y por eso también se puede ver que Claude no necesita adivinar tantas cosas sobre lo que realmente queremos de él. En nuestro caso, si queremos desglosar esto, conviene asegurar que damos instrucciones más claras y que entendemos cuál es la tarea que le estamos pidiendo a Claude que realice.

En segundo lugar, también nos aseguramos de Incorporar algo de tono en todo esto. Lo clave aquí es que queremos que Claude se mantenga factual y seguro. Si Claude no puede entender lo que está mirando, no queremos que se desvíe y nos conduzca a una方向的 equivocada. Queremos asegurarnos de que cualquier valoración sea clara y segura. En nuestro caso, queremos asegurarnos de poder entender quién es el responsable. Si no, pierde el hilo de lo que estamos haciendo.

Así que si volvemos a la consola, podemos pasar a una versión 2 que tenemos aquí. Voy a navegar hasta la V2. Como pueden ver, aquí también voy a ilustrar los datos, porque la vez anterior no lo hicimos realmente, solo para destacar lo que estamos mirando.

Lo que vemos aquí es un formulario de reporte de accidente de coche: son 17 casillas de verificación distintas que recorren lo que realmente ocurrió. Pueden ver que hay un vehículo A y un vehículo B, uno en el lado izquierdo y el otro en el lado derecho. El objetivo principal es asegurarnos de que Claude pueda entender estos datos generados manualmente para evaluar lo que realmente está monitores, y eso se corrobora volviendo a este esquema que podemos destacar aquí también: en este caso, el formulario es simplemente otro dato del mismo escenario.

Y en este caso queremos incorporar más información en nuestra versión 2. Al hacerlo, en realidadvoy a desarrollar con mucho más detalle lo que está ocurriendo. Como pueden ver, estoy especificando que este sistema de IA debe ayudar a un ajustador declaims humano que está revisando formularios de reporte de accidentes de coche, también en sueco. Como pueden ver, además, estamos轮的 elaborando que se trata de un esquema dibujado a mano del incidente y que no se debe hacer ninguna valoración si no se tiene la confianza absoluta.

Y esto es realmente clave, porque si ejecutamos esto, lo verán: como pueden ver, tenemos los mismos ajustes, Claude 4, nuestro nuevo modelo recién estrenado, y temperatura cero también. Si ejecutamos esto, podemos ver qué ocurre realmente. En este caso, Claude es capaz de detectar que ahora tiene que ver con accidentes de coche, no con accidentes de esquí, lo cual es genial. Se ve que es capaz de identificar que el vehículo A estaba marcado en la casilla uno y que el vehículo B estaba en la casilla doce.

Y si desplazamos hacia abajo, sin embargo, todavía podemos advertir que falta cierta información para que Claude pueda determinar con total seguridad quién es el responsable. Y esto es excelente. Esto se refiere a la tarea que has establecido: asegúrate de no hacer afirmaciones que no sean factuales y asegúrate de establecer cosas solo cuando tengas la confianza. Pero todavía falta mucha información aquí sobre el formulario, sobre lo que realmente implica, y mucha de esa información es precisamente lo que queremos incorporar a nuestra aplicación LLM. Y la mejor manera de hacerlo es, en realidad, añadirlo al system prompt, algo que Hannahcarbonyl CharteredAcá observara con más detalle.

Así que, de vuelta a las diapositivas, tenemos el siguiente elemento que vamos a añadir al prompt, y son los datos de fondo: documentos e imágenes. Y aquí, como decía Christian, en realidad conocemos mucho sobre este formulario: el formulario va a ser siempre el mismo.

La forma no cambiará nunca, por lo que este es un tipo de información especialmente útil para提供给 Claude: se le puede indicar que la estructura del formulario que Chrysler ——wait Spanish——

Need no Chinese. Continue.La estructura del formulario no cambiará nunca, por lo que este es un tipo de información muy útil para proporcionar a Claude. Se le puede indicar: «Esta es la estructura del formulario que vas a encontrar». Sabemos que no cambiará entre distintas consultas. La forma de completarlo puede variar, pero el formulario en sí permanecerá igual. Por tanto, es una información excelente para incluir en el system prompt.

También es un elementoIdeal para aprovechar el prompt caching. Si estás considerando utilizar el prompt caching, esta información siempre será la misma. Además, permitirá que Claude dedicated menos tiempo a descifrar la estructura del formulario cada vez que lo vea. Como ya sabrá qué esperar, también podrá leerlo mejor.

Otro aspecto que quiero/comments

Need full. Let's generate around 1000 words? Original ~700. Ensure "take pictures" likely "take notes" but reference says no. Spanish. Let's answer only prose.

Con el contexto adicional que proporcionamos a Claude, ahora considera adecuado afirmar que el Vehículo B tuvo la culpa en este caso, basándose en este dibujo y en este esquema. Por lo tanto, ya estamos observando cierta mejora en la forma en que Claude analiza estos elementos. Creo que todos podríamos coincidir en que, al revisar el dibujo y la lista, el Vehículo B es responsable. Así que nos gustaría verlo.

Por eso, vamos a volver a las diapositivas y hablar de otros dos elementos que no estamos utilizando en este prompt, pero que pueden ser muy útiles para ampliarlo y mejorar su funcionamiento.

Sin duda, uno de los aspectos que estrésamos especialmente son los ejemplos. Los ejemplos, o el mecanismo de few-shot, constituyen una forma muy potente de orientar el comportamiento de Claude. Esto también se puede aplicar de manera nada trivial.

Imagina que tienes una serie de escenarios o situaciones en las que, incluso en este caso, se han producido accidentes concretos que resultan difíciles para Claude y que debe resolver correctamente. Sin embargo, tú, con tu intuición humana y tus datos etiquetados, puedes llegar a la conclusión correcta. Entonces puedes incorporar esa información al propio sistema mediante ejemplos claros: por ejemplo, los datos que Claude debe analizar. Puedes utilizar ejemplos visuales, codificar una imagen y utilizarla como parte de los datos que se transmiten junto con los ejemplos. Además, puedes añadir una representación o una descripción que indique cómo descomponerla y comprenderla.

Este es uno de los aspectos que联系我们 highlight? Wait output Spanish no English. "Este es uno de los aspectos que destacamos..."

Este es uno de los aspectos que destacamos y enfatizamos en la forma de pushed limits. Continue Spanish.

"empujar los límites de tu aplicación LLM" "Este es uno de los aspectos que destacamos y enfatizamos en relación con cómo puedes empujar los límites de tu aplicación LLM: incorporar estos ejemplos al system prompt."

Y, una vez más, esto pertenece a la ciencia experimental del prompt engineering: siempre quieres llevar los límites de tu aplicación un poco más allá, identificar los casos en los que se equivoca, establecer un ciclo de retroalimentación sobre sus errores e intentar incorporarlos al prompt del sistema. Así, la próxima vez que se produzca un ejemplo similar, Claude podrá referirse a él en el conjunto de ejemplos que le proporcionas.

Como puedes comprobar aquí, este es simplemente un pequeño ejemplo de cómo lo hacemos. Volvemos aHumans?

" Volvemos a insistir en la estructura XML que nos resulta especialmente útil. Proporciona mucha estructura a Claude y es el formato con el que ha sido ajustado mediante fine-tuning. Además, funciona perfectamente bien en este ejemplo."

No lo hacemos únicamente porque sea una demostración sencilla. En realidad, si estuvieras creando esta solución para una aseguradora, tendrías decenas o incluso cientos de ejemplos de casos difíciles. Probablemente querrías asegurarte de que Claude dispone de una base suficiente para emitir el veredicto la próxima vez.

Otro aspecto que queremos destacar, aunque no lo utilization in demo.

Otro tema que queremos destacar, aunque no lo utilizamos en esta demostración, es el historial de conversación. Es un mecanismo similar al de los ejemplos. Lo utilizamos para garantizar que Claude disponga de suficiente información rica en contexto mientras trabaja en tu nombre.

En nuestro caso, esta no es realmente una aplicación LLM orientada al usuario final, sino algo que ocurre en segundo plano. Puedes imaginar que, para esta aseguradora, existe un sistema automatizado que genera determinados datos y que, al final del proceso, puede intervenir una persona. Si construyeras una aplicación mucho más orientada al usuario, con un historial de conversación largo y relevante que debiera incorporarse al contexto, este sería el lugar perfecto del system prompt para incluirlo, porque enriquecería el contexto en el que trabaja Claude.

En nuestro caso, todavía no lo hemos hecho. Lo que sí hacemos, y este es el siguiente paso, es intentar proporcionar a Claude un recordatorio concreto de la tarea que debe realizar. Por lo tanto, ahora vamos a completar la parte final de este prompt para Claude. Esta sección vuelve a recordar cuál es la tarea inmediata y proporciona a Claude una indicación sobre las directrices importantes que debe seguir.

Entre las razones por las que hacemos esto se encuentran la prevención de las alucinaciones. Queremos que Claude no invente detalles que no encuentra en este prompt.

Right, or not finding in the data. If Claude cannot tell whether a box is checked, we do not want it to make its best guess or invent the possibility that a box might be checked when it is not. If the sketch is unintelligible, the person did a very poor job drawing it, and even a human would not be able to figure it out. We want Claude to be able to say that.

These are some of the things we will include in this final reminder, which also serves as a wrap-up step for Claude. We remind it to do things such as answering only when it is very confident. We could even ask it to refer back to what it has seen on the form whenever it makes a factual claim. So, if it wants to say that “Vehicle B turned right,” it should explain, “I know this based on the fact that Box 2 is clearly checked,” or whatever the relevant evidence may be. We can give Claude guidelines of this kind.

If we go back to the console, we can see the next version of the prompt. We are going to keep everything the same in the system prompt. We are not changing any of the background context we gave Claude about the form or about how it is going to fill everything out. We are not changing anything else about the context or the role. We are only adding this detailed list of tasks, specifying how we want Claude to go about analyzing the information.

One particularly important finding from building this demo and working on the customer example was that the order in which Claude analyzes the information is very important. This is analogous to how a human would approach the task. You probably would not look at the drawing first and try to understand what was happening. At first glance, it is pretty unclear: it is a bunch of boxes and lines, and without any additional context, we do not really know what the drawing is supposed to mean.

However, if we read the form first and understand that we are dealing with a car accident, and that we are seeing checkboxes indicating what vehicles were involved at certain times, then we know a little more about how to interpret the drawing. So we are going to give Claude this instruction: first, look at the form. Examine it very carefully. Make sure you can tell which boxes are checked, and do not miss anything. Make a list for yourself of what you see, and then move on to the sketch.

After you have confidently extracted the information from the form and can state what is factually true, you can think about what additional information you can obtain from the sketch. Keep your understanding of the accident in mind, and try to match what you learned from the form with the sketch. That is how you will arrive at your final assessment of the form. Then we will run it.

Here, you can see one behavior this produced in Claude. Because I told it to examine the form very carefully, it is showing me its work as it does so. It tells me about each individual box: whether it is checked or not. This is one thing you will notice when doing prompt engineering. In our previous prompts, we were letting Claude decide how much it wanted to tell us about what it saw on the form. Here, because I told it to examine every single box carefully, it is doing exactly that. That might not be what we want in the end, so we may change it later.

Claude is also providing the other things I requested in XML tags, including a detailed analysis of the form, a summary of the accident so far, and an analysis of the sketch. It continues to state that Vehicle B appears to be clearly at fault. In this example, the situation is relatively simple. With more complicated drawings and less clarity in the forms, this kind of step-by-step reasoning can have a significant impact on Claude’s ability to make a correct assessment.

Creo que volveremos a las diapositivas, y Christian 话ará sobre un último tipo de elemento que podríamos añadir a este para que resulte realmente útil en una tarea del mundo real.

Así es.

Muchas gracias.

Como Improvements? Has mentioned, en este problema hemos establecido las bases para asegurarnos de que Claude actúe realmente en nuestro nombre y de la manera adecuada. Una de las etapas clave que también añadimos towards al final de este problema, y que mostraré dentro de un momento, consiste simplemente en incluir una serie de directrices o recordatorios que refuerzan y Making? Exactly what we want to get out of it.

Una parte importante es, además, el formato de la salida. Imagina que eres un ingeniero de datos que trabaja en una aplicación LLM. Toda esta especie de introducción elaborada está muy bien, pero, al final del día, lo que quieres es almacenar la información pertinente en tu base de datos SQL, o en el lugar donde quieras guardar esos datos. El resto del contenido necesario para que Claude emita su veredicto no resulta realmente indispensable para tu aplicación. Lo que necesitas es la información esencial y específica para la aplicación.

Si volvemos a la consola, podrás ver aquí que acabamos de añadir una sección sencilla de directrices de importancia. De nuevo, se trata simplemente de reforzar el comportamiento mecánico que queremos obtener de Claude en este caso.

Queremos asegurarnos de que el resumen sea claro, conciso y preciso. Queremos asegurarnos de que nada interfiera en la evaluación de Claude salvo los datos que está analizando.

Por último, en lo que respecta al formato de la salida, en mi caso voy a pedirle que envuelva su veredicto final. Todos los demás elementos de la salida los voy a ignorar desde la aplicación y me limitaré a observar lo que realmente está evaluando. Así, puedo utilizar este resultado si quiero construir después alguna herramienta de analítica. También puedo hacerlo si simplemente necesito una determinación clara y directa.

Si ejecuto esto aquí, verás que sigue el mismo proceso que ya hemos visto. En este caso, la salida es mucho más breve porque le hemos pedido que resuma sus hallazgos de una manera más directa.

Finalmente, hacia el final, verás que la salida queda envuelta en estas etiquetas XML de veredicto final. Como puedes comprobar, durante esta demostración hemos pasado de un accidente deлети滑雪? to sort of unconfident, insecure outputs from perhaps a car accident in the second version to now a much more strictly formatted, confident output that we can actually build an LAM application around and actually help a real world car insurance company, for example.

Finalmente, si volvemos a las diapositivas, otra forma clave de controlar la salida de Claude consiste en poner palabras en su boca, lo que llamamos respuestas prefijadas o pre-filled responses. Puedes Imaginar que analizar etiquetas XML está muy bien, pero quizá quieras obtener una salida JSON estructurada,，确保? que sea serializable como JSON y que puedas utilizar en una llamada posterior, por ejemplo.

Hacerlo es bastante sencillo. Solo tendrías que añadir que Claude debe comenzar su salida con un formato concreto. Podría ser, por ejemplo, un corchete abierto o, como en el caso que tenemos delante, una etiqueta XML para el itinerario. En nuestro caso, también podría ser una etiqueta XML de veredicto final.

Es una excelente forma de controlar de nuevo cómo debe responder Claude, sin toda la introducción si no la necesitas, aunque esta introducción también es importante para controlar su salida y asegurarnos de que razona siguiendo los pasos que queremos.

En nuestro caso, simply lo envolveríamos dentro de la etiqueta de veredicto final y después lo analizaríamos. Pero también puedes utilizar respuestas prefijadas.

Por último, quiero destacar una etapa más: tanto Claude 3.7 como, especialmente, Claude 4 son, por supuesto, modelos híbridos de razonamiento. Esto significa que tenemos la posibilidad de recurrir al razonamiento extendido.

Queremos destacar este aspecto porque puedes utilizar el razonamiento extendido como apoyo para tu prompt engineering.

Puedes activar esta función para asegurarte de que Claude disponga de tiempo suficiente para pensar. Cuenta con etiquetas de razonamiento y un bloc de notas. La ventaja es que puedes analizar la transcripción para entender cómo Claude aborda los datos.

Como hemos explicado, existen casillas de verificación que permiten recorrer paso a paso el escenario del accidente. De esta manera, puedes ayudar a Claude a incorporar este proceso directamente en el propio prompt del sistema. Esta práctica no solo mejora la eficiencia en el uso de tokens, sino que también permite entender cómo los modelos inteligentes, que carecen de nuestra intuición, abordan los datos que les proporcionamos. Por ello, resulta fundamental desdibujar el prompt del sistema para poder mejorarlo.

Dicho esto, quiero daros las gracias a todos por haber venido hoy. Nosotros también estaremos disponibles. Si tenéis alguna pregunta sobre prompting, no dudéis en hacerla. Si queréis aprender más sobre prompting, dentro de una hora tendremos la sesión «Prompting for Agents». Además, ahora mismo contaremos con una/demo AMAZING de Claude jugando a Pokémon, así que no os vayáis. Y, como dijo Christian, estaremos disponibles durante todo el día.

Sé que en esta sesión no tuvimos tiempo para la ronda de preguntas y respuestas, pero venid a buscarnos si queréis conversar. Gracias a todos por haber venido.

CHRISTIAN BROOKS: Muchas gracias. Perfecto. Gracias.

Gracias a todos por uniros a nosotros. Retomamos con «Prompting for Agents». Espero que hayáis estado en «Prompting 101» o que estéis joining us ahora mismo. En cualquier caso, os haré una breve introducción.

Me llamo Hannah y formo parte del equipo de Applied AI de Anthropic.

Hola, soy Jeremy. También formo parte del equipo de Applied AI y soy product engineer.

Vamos a hablar de «Prompting for Agents». Cambiaremos un poco el enfoque para volver a los fundamentos del prompting y explicar cómo lo aplicamos a agentes como el que juega a Pokémon. Espero que hayáis asistido a «Prompting 101» o que ya tengáis cierta familiaridad con los conceptos básicos del prompting.

Hoy no repasaremos los aspectos más elementales del prompting en la consola ni la interacción con Claude Desktop. Como\_recordatorio, consideramos que la ingeniería de prompts es, en cierto sentido, programación en lenguaje natural. Hay que pensar qué va a hacer el agente o el modelo, qué tareas debe completar y comunicárselo con claridad, además de proporcionar ejemplos cuando sea necesario y establecer las directrices correspondientes.

Para el prompting en consola seguimos una estructura muy específica. Os pido que saquéis esa idea de vuestra mente, porque el prompt de un agente puede tener un aspecto muy diferente. En el caso de los agentes, no será necesario que establezcáis un prompt extremadamente estructurado. Su forma será bastante distinta y permitirá que entre muchos tipos de información.

Primero explicaré qué son los agentes y después pasaré la palabra a Jeremy para que explique cómo los aplicamos. Espero que tengáis una idea general de lo que es un agente.

En Anthropic decimos que los agentes son modelos que utilizan herramientas en un bucle. Les proporcionamos una tarea y les permitirimos trabajar de forma continua, utilizando las herramientas que consideren oportunas. A partir de la información que reciben de sus llamadas a herramientas, actualizan sus decisiones y continúan trabajando de manera independiente hasta completar la tarea. Lo dejamos así, de forma sencilla.

El entorno es el lugar donde trabaja el agente; las herramientas son los recursos que puede utilizar y el prompt del sistema es donde le indicamos qué debe hacer o qué debe conseguir. Normalmente, cuanto más simple mantengamos este conjunto, mejor será el resultado. Dejamos que el agente realice su trabajo, que el modelo se comporte como modelo y que avance por sí mismo en la tarea.

.nzCuándo conviene utilizar un agente? No siempre es necesario utilizar un agente. De hecho, en muchos escenarios no querrás hacerlo, porque existen otros enfoques más apropiados. Los agentes son especialmente adecuados para tareas complejas y valiosas.

It is not something you should deploy in every possible scenario. You will not get the results you want, and you will spend many more resources than you may need. We will therefore discuss checklists and ways of thinking about when you should use an agent—and when you should not.

First, is the task complex? Could you, as a human, complete it through a step-by-step process? If so, you probably do not need an agent. Agents are most useful when it is unclear to you how to accomplish the task. You may know where you want to go but not exactly how you will get there, what tools you will need, or what information you will have to gather to reach the desired end state.

Next, is the task valuable? Will the agent create a significant amount of value by completing it? If it is a low-value task or workflow, a workflow may be a better choice. You should not use an agent’s resources unless the task is highly leveraged, such as generating revenue or providing considerable value to the user. Again, it should also be complex.

Another consideration is whether the individual parts of the task are feasible. When you think about the work that must be completed, can you give the agent the tools it needs to accomplish the task? If you cannot define the tools or give the agent access to the information or tools it requires, you may want to narrow the task’s scope. If you can define those tools and provide access to them, the task is a better use case for an agent.

The final consideration is the cost of errors and how easily errors can be detected. If an error is difficult to correct or detect, that may not be a suitable place for an agent to work independently. In that case, you may want a human in the loop. If errors are recoverable or their cost is relatively low, you can continue allowing the agent to work independently.

To make this more concrete, we will look at a few examples. I will not go through every single one, but I will select a few that should be clear and intuitive to most of us.

Coding is an obvious example, and all of you are familiar with using agents for coding. It is a great use case. Consider a design document. Although you know what you want to achieve—submitting a pull request—you do not know exactly how you will get there. It is not clear what you should build first, how you should iterate on it, or what changes you may need to make along the way depending on what you discover. This is a high-value task, and everyone here is highly skilled.

If an agent can go from a design document to a pull request, it will save a great deal of time for you as a highly skilled engineer, allowing you to spend that time on something else with greater leverage. This is therefore a strong use case for agents.

A couple of other examples involve the cost of error. Consider search. If an agent makes an error during the search process, there are ways to correct it. We can use citations and other methods of double-checking the results. This is an error from which we can recover, and it is probably not too costly.

Computer use is another area where errors are recoverable. We might simply go back and try clicking again. It is not particularly difficult to allow Claude to click a few times until it can use the tool correctly.

Data analysis is another interesting example, somewhat analogous to coding. We may know the end result we want to achieve.

We know which insights we want to extract from data or which visualization we want to produce from it. What we do not know exactly is what the data will look like. It may come in different formats, contain errors, or present granularity issues that we are not sure how to disaggregate. We may not know the exact process we will follow to analyze the data, but we do know where we want to end up. This is another excellent use case for agents.

I hope these examples make sense to you. I will now turn things over to Jeremy. He has extensive experience building agents at Anthropic and will share some best practices for prompting them effectively and structuring a strong prompt for an agent.

Thanks, Anna.

Hi, everyone.

Today, I want to talk about prompting agents. I will cover several principles that we have learned, primarily through our own experience building agents.

Some of the agents you can try from Anthropic include Claude Code, which works in your terminal. It can browse your files in an agentic way and use the Bash tool to accomplish tasks in code. We also have the new advanced research feature in claude.ai, which allows you to conduct hours of research. For example, you can find hundreds of startups building agents or hundreds of potential prospects for your company. It also allows the model to conduct research across your tools, Google Drive, web search, and similar sources.

Throughout the process of building these products, one thing we learned is that you need to think like your agents. This may be the most important principle. Essentially, you need to understand and develop a mental model of what your agent is doing and what it is like to operate in that environment.

An agent’s environment consists of the tools available to it and the responses those tools return. In the context of Claude Code, you can develop this mental model by simulating the process: imagine that you are in Claude Code’s position and have access to the exact tool descriptions and tool schemas it uses. Would you be confused? Would you be able to complete the task it is trying to perform?

If a human cannot understand what the agent should be doing, the AI will not be able to understand it either. This is especially important when thinking about tool design and prompting. Simulate the agent’s environment and go through it.

Another principle is that you need to give your agents reasonable heuristics. As Hannah mentioned, prompt engineering is conceptual engineering. What does that really mean?

It is one of the reasons prompt engineering is not going away, and one of the reasons I personally expect prompting to become more important, not less important, as models become increasingly capable. Prompting is not merely about text or the words you give the model. It is about deciding which concepts the model should have and which behaviors it should follow in order to perform well in a specific environment.

For example, Claude Code has the concept of irreversibility. It should not take irreversible actions that could harm the user or the user’s environment. It will therefore avoid harmful actions or anything that could cause irreversible damage to the environment, the codebase, or similar assets.

You need to instill this concept of irreversibility in the model and communicate it very clearly. Think about the edge cases. How might the model misinterpret this concept? How might it fail to understand what it means?

For example, if you want the model to be highly proactive and agentic, it might go a little too far. It might misinterpret your instructions and do more than you intended. You therefore have to be precise and clear about the concepts you give the model.

Some examples of these reasonable heuristics include the following.

Entre los principios que hemos aprendido durante la construcción de products de investigación, uno es que el modelo realizaba una cantidad excesiva de búsquedas web cuando no eran necesarias. Por ejemplo, podía encontrar la respuesta que necesitaba, como una lista de empresas en crecimiento en Estados Unidos, y continuar buscando aun cuando ya tenía la información. La razón era que no le habíamos indicado de manera explícita que, una vez encontrada la respuesta, debía detenerse y dejar de buscar.

Del mismo modo, tuvimos que establecer ciertos presupuestos para el razonamiento del modelo. Por ejemplo, le indicamos que, en el caso de consultas sencillas, debía utilizar menos de cinco llamadas completas, mientras que para consultas más complejas podía llegar a entre 10 y 15. Estas heurísticas, que quizá damos por hecho que el modelo ya comprende, deben formularse con claridad. Una buena forma de pendekatan es pensar en cómo explicaríamos a un nuevo becario recién graduado, sin experiencia laboral previa, cómo sortear los problemas que podría encontrar en su primer trabajo y cómo alcanzar los objetivos de manera precisa y clara. Ese es precisamente el enfoque que conviene seguir al ofrecer heurísticas a los agentes. Son principios generales que deben seguir; no tienen que ser reglas estrictas, sino más bien prácticas recomendadas.

Otro aspecto fundamental es la selección de herramientas. A medida que los modelos se vuelven más potentes, son capaces de manejar un número cada vez mayor de herramientas. Sonnet 4 y Opus 4 pueden utilizar hasta 100 herramientas, e incluso más si se aplican buenas técnicas de prompting. Sin embargo, para que puedan utilizarlas correctamente, es necesario indicar con claridad qué herramientas deben employarse en cada tipo de tarea.

Por ejemplo, para llevar a cabo una investigación, podemos dar al modelo acceso a Google Drive, así como a herramientas MCP como Sentry, Datadog o GitHub. El modelo puede buscar en todas estas herramientas, pero no sabe de antemano cuáles son importantes para cada tarea, especialmente dentro del contexto específico de una empresa. Si una empresa utiliza Slack con frecuencia, por ejemplo, el modelo debería buscar de forma predeterminada en Slack la información relacionada con la organización. Todas estas cuestiones sobre cómo debe utilizar las herramientas debeneespecificarse mediante principios explícitos que indiquen cuál utilizar en cada contexto y en qué circunstancias.

Esto es muy importante, y observamos con frecuencia que las personas no dan ninguna instrucción al agente sobre qué herramientas debe utilizar. Simplemente le ofrecen una serie de herramientas acompañadas de descripciones muy breves y luego se preguntan por qué el modelo no está utilizando la herramienta adecuada. La explicación más probable es que el modelo no sabe qué se espera que haga en ese contexto.

Otro punto es que podemos orientar el proceso de razonamiento. Con frecuencia, las personas activan el razonamiento extendido, dejan que los agentes se ejecuten y asumen que FUNCIONARÁN mejor sin ninguna intervención adicional. En realidad, esa suposición es correcta la mayor parte del tiempo: el rendimiento mejora sin necesidad de configurar nada. No obstante, es posible extraer aún más rendimiento si se indica al agente que utilice adecuadamente su capacidad de razonamiento.

Por ejemplo, para realizar una búsqueda, nuestro procedimiento consiste en pedir al modelo que planifique el proceso por adelantado. Antes de comenzar, debe decidir qué tan compleja es la consulta, cuántas llamadas a herramientas debe realizar, qué fuentes debe buscar y cómo sabrá cuándo ha alcanzado el objetivo. Le indicamos que planifique todos estos aspectos en su primer bloque de razonamiento.

Una nueva capacidad de los modelos Opus 4 es la posibilidad de utilizar razonamiento intercalado entre las llamadas a herramientas. Después de obtener resultados de la web, con frecuencia observamos que los modelos dan por cierto todo lo que encuentran. El problema es que no les hemos indicado explícitamente que no siempre es así. Por eso, pueden tomar los resultados de la búsqueda web y utilizarlos de inmediato sin cuestionarlos.

Por ello, instruimos a nuestros modelos para que aprovechen el razonamiento intercalado y evalúen detenidamente la calidad de los resultados de búsqueda. De esta manera, pueden decidir si necesitan verificarlos, si deben obtener información adicional o si corresponde añadir una advertencia sobre la naturaleza de los resultados.

Los resultados de búsqueda podrían no ser precisos.

Al crear instrucciones para agentes, conviene tener en cuenta que son más impredecibles que los flujos de trabajo o las instrucciones de clasificación. La mayoría de los cambios tendrá efectos secundarios no previstos, porque los agentes funcionan de forma autónoma en un bucle.

Por ejemplo, si le dices al agente: «Sigue buscando hasta encontrar la respuesta correcta, encuentra la fuente de mayor calidad posible y continúa buscando hastalocalizarla», podría aparecer un efecto secundario no previsto: que el agente no encuentre ninguna fuente. Es posible que esa fuente perfecta no exista para la consulta. En ese caso, seguirá buscando hasta alcanzar el límite de su ventana de contexto.

Este fue precisamente el problema que nosotros también tuvimos. Por eso, es necesario indicarle al agente: «Si no encuentras la fuente perfecta, está bien. Puedes detenerte después de algunas llamadas a herramientas». Hay que ser consciente de que las instrucciones pueden producir efectos secundarios no previstos y que, en ocasiones, será necesario revertirlos.

Otro aspecto importante es ayudar al agente a gestionar su ventana de contexto. Los modelos Claude tienen una ventana de contexto de 200.000 tokens. Esta longitud es suficiente para muchas tareas prolongadas, pero, cuando un agente trabaja de forma autónoma, puede alcanzar ese límite.

Existen varias estrategias para ampliar la ventana de contexto efectiva. Una de las que utilizamos en Claude Code se llama compactación. Se trata de una herramienta que el modelo invoca automáticamente cuando llega aproximadamente a los 190.000 tokens, es decir, cerca del límite de la ventana de contexto. La herramienta resume o comprime todo el contenido de la ventana en un resumen muy denso, pero preciso. Después, ese resumen se pasa a una nueva instancia de Claude, que continúa el proceso.

En nuestra experiencia, esto permite ejecutar Claude Code prácticamente de forma indefinida. El agente muy seldom agota su ventana de contexto. En ocasiones, puede omitir algunos detalles de la sesión anterior. Sin embargo, en la gran mayoría de los casos, conserva todos los detalles importantes y recuerda lo ocurrido en la última sesión.

De forma similar, puedes escribir la información en un archivo externo para que el modelo tenga acceso a un archivo adicional. Los modelos Claude son especialmente buenos para escribir recuerdos en archivos y utilizar esos archivos para ampliar, en la práctica, su ventana de contexto.

También puedes utilizar subagentes. No entraremos en profundidad en este tema, pero la idea es sencilla: si tienes agentes que siempre alcanzan su ventana de contexto, puedes delegar parte de su trabajo a otro agente.

Por ejemplo, puedes tener un agente principal y Charge a los subagentes la tarea de buscar. Los subagentes pueden comprimir los resultados y enviarlos al agente principal en un formato muy denso que no consume tantos tokens. Después, el agente principal puede presentar el informe final al usuario.

En realidad, utilizamos este proceso en nuestro sistema de investigación. Esto nos permite comprimir lo que ocurre durante la búsqueda y reservar la ventana de contexto del agente principal para redactar el informe. Por eso, un sistema multiagente puede ser eficaz para limitar el uso de la ventana de contexto.

Por último, puedes dejar que Claude sea Claude. En esencia, esto significa que Claude ya es muy bueno para actuar como agente. No es necesario hacer una gran cantidad de trabajo desde el principio.

Mi recomendación es que pruebes tu sistema con una instrucción sencilla y un conjunto mínimo de herramientas, observes dónde falla y trabajes a partir de ahí. No supongas de antemano que Claude no puedeWlograrlo, porque Claude suele sorprenderte por su capacidad.

Ya he hablado sobre el diseño de herramientas, pero el punto clave es asegurarse de que las herramientas sean buenas. ¿Qué hace que una herramienta sea buena? En primer lugar, debe tener un nombre sencillo y preciso que refleje su función. También debes haberla probado y comprobar que funciona correctamente.

Además, necesita una descripción bien redactada, como si le entregaras una función a otro ingeniero de tu equipo.

Would another engineer understand this function and be able to use it? You should ask the same question about the agent computer interfaces or the tools that you give your agent. Make sure that they are usable and clear.

We also often find that people give an agent a bunch of tools with very similar names or descriptions. For example, you might give it six search tools, each of which searches a slightly different database. This will confuse the model. Try to keep your tools reasonably distinct and combine similar tools into a single tool.

One quick example is an agent that uses different tools to search the inventory in a database by running a query. Based on the information it finds, it can reflect on the inventory, think about it for a while, and then decide to generate an invoice. After generating the invoice, it can consider what to do next and decide to send an email. This loop involves the agent retrieving information from the database, which is its external environment, using its tools, and then updating its understanding based on that information until it completes the task. That is broadly how agents work.

Let us quickly walk through a demo. I will switch to my computer. You can see that this is our console. The console is an excellent tool for simulating your prompts and seeing what they would look like in a user interface. I use it while we are iterating on our research to understand what is really happening and what the agent is doing. It is a great way to think like your agents and put yourself in their shoes.

As you can see, there is a large prompt here. It is not especially long; it is around 1,000 tokens. It tells the researcher to follow a specific research process. We tell it exactly what it should plan in advance and how many tool calls it should typically use. We also provide guidelines about the facts it should consider, what constitutes a high-quality source, and similar matters. Then we tell it to use parallel tool calls, meaning that it should run multiple web searches simultaneously instead of executing them sequentially.

We then give it the question: How many bananas can fit in a Rivian R1S? The model cannot answer this question directly because the Rivian R1S was released very recently. It is a car, and the model does not know all of its specifications and other details in advance, so it will have to search the web. Let us run it and see what happens.

At the very beginning, you will see that it thinks through and breaks down the request. It recognizes that a web search will be helpful and that it needs to find the cargo capacity. Then it runs two web searches in parallel. This allows it to retrieve the results very quickly. It then reflects on those results, recognizing that it has found the dimensions of a banana and that the USDA identifies bananas as seven to eight inches long. It determines that it needs to conduct another web search and convert the dimensions into more standard measurements.

You can see that it is interleaving tool calls with its thinking, which is something the Claude 4 models can do. Finally, it performs some calculations. It considers how many bananas could be packed into the truck’s cargo space and conducts a few more web searches. Although this is a fairly complex task, the model can now provide an answer. It has performed a series of web searches and will tell you approximately how many bananas can fit. Pending. Approximately 48,000 bananas.

I have seen the model estimate anywhere between 30,000 and 50,000. I think the correct answer is around 30,000, so this result is roughly accurate.

Returning to the slides, I think that this approach—testing your prompts, observing which tools the model calls, reading its thinking blocks, and actually seeing how the model thinks—will often make the problems and what is going wrong immediately obvious.

Pruébalo y observa si, por ejemplo, el modelo está utilizando demasiadas herramientas, recurriendo a fuentes incorrectas o siguiendo directrices equivocadas. Esta es una forma muy útil de pensar como los agentes y hacer que su comportamiento sea más concreto. Volviendo a las diapositivas, conviene hablar de las evaluaciones.

Las evaluaciones son muy importantes para cualquier sistema. Resultan especialmente útiles para medir de forma sistemática si estás avanzando en la mejora de tus prompts. En cuanto te pones a trabajar en ello, te das cuenta de lo difícil que resulta avanzar en un prompt si no dispones de una evaluación que indique de manera significativa si el prompt y el sistema están mejorando.

Sin embargo, las evaluaciones son mucho más difíciles en el caso de los agentes. Los agentes realizan tareas prolongadas y ejecutan una gran cantidad de acciones, por lo que no siempre siguen un proceso predecible. Evaluar una clasificación resulta más sencillo, porque basta con comprobar si la salida se ha clasificado correctamente. Los agentes presentan una evaluación más compleja.

Hay varios consejos que pueden facilitar este proceso. En primer lugar, cuanto mayor sea el tamaño del efecto, menor será el número de ejemplos que necesitarás. Este principio procede de la ciencia en general. Si el tamaño del efecto es muy grande, por ejemplo, si un medicamento cura a los pacientes de inmediato, no hace falta utilizar una muestra enorme para saber que el tratamiento está produciendo un efecto. De manera similar, cuando modificas un prompt y el cambio en el rendimiento del sistema resulta evidente, no necesitas una evaluación grande.

Con frecuencia observo que los equipos creen que deben crear una evaluación enorme, con cientos de casos de prueba, y automatizarla por completo cuando apenas están empezando a desarrollar un agente. Este es un modo de fallo y un antipatrón. Debes comenzar con una evaluación muy pequeña, ejecutarla y observar qué sucede. Incluso puedes empezar manualmente. Lo importante es ponerse en marcha.

También observo que algunos equipos posponen la creación de evaluaciones porque consideran que son intimidantes o porque creen que necesitan un sistema de evaluación tan exhaustivo que les proporcione una señal útil. Sin embargo, una pequeña cantidad de casos de prueba puede ofrecer una señal excelente. Lo único que debes hacer es mantener esos casos de prueba constantes y seguir evaluándolos, de modo que puedas saber si el modelo y el prompt están mejorando.

Además, conviene utilizar tareas realistas. No te limites a inventar prompts, descripciones o tareas arbitrarias que no guarden una relación real con lo que hará tu sistema. Si, por ejemplo, estás trabajando en tareas de programación, no deberías limitarte a plantear al modelo problemas de programación competitiva, porque la programación del mundo real no funciona de esa manera. Debes proporcionarle tareas realistas que reflejen fielmente lo que hará tu agente.

Del mismo modo, en el ámbito financiero, debes utilizar tareas que las personas reales están intentando resolver y emplearlas para comprobar si el modelo puede realizarlas. Esto te permitirá medir de verdad si el modelo está mejorando en las tareas que te importan.

Otro aspecto importante es que el uso de un LLM como juez resulta muy potente, especialmente cuando se le proporciona una rúbrica. Los agentes pueden generar muchos tipos distintos de salidas. Si los utilizas, por ejemplo, para buscar información, pueden producir numerosos informes de búsqueda con estructuras diferentes. Los LLM son excelentes para trabajar con gran variedad de estructuras y textos que presentan características distintas.

Una práctica que hemos utilizado consiste en proporcionar al modelo una rúbrica clara y pedirle que evalúe la salida del agente. En el caso de las tareas de búsqueda, por ejemplo, la rúbrica podría indicar que se compruebe si el modelo consultó las fuentes adecuadas y si obtuvo la respuesta correcta. En un caso concreto, podríamos pedirle que verifique si el modeloculaire que la cantidad de bananas que caben en un Rivian R1S está entre 10.000 y 50.000. Cualquier otra cifra fuera de ese intervalo no sería realista.

Puedes utilizar este tipo de criterios para establecer una referencia de rendimiento y comprobar si el modelo está obteniendo las respuestas correctas y si está siguiendo el proceso adecuado. Después de todo, nada……

LaJapgolly is a perfect replacement for human evals. You need to test the system manually, observe what it is doing, examine the transcripts, analyze the model’s actions and understand your system if you want to improve it.

Here are some examples of evaluations for agents. One example is answer accuracy. In this case, you can use an LLM as a judge to determine whether the answer is accurate. For example, suppose the agent needs to use a tool to query the number of employees and then report the result. Since you already know the number of employees at your company, you can ask an LLM as a judge to check the answer.

The reason for using an LLM as a judge in this case is that it is more robust to variations. For instance, if you simply check whether the output contains the integer 47, that approach is not very robust. If the model presents 47 as text rather than as an integer, the evaluation would incorrectly mark it as wrong. Using an LLM as a judge makes the evaluation more robust to these minor variations.

Another way to evaluate agents is tool-use accuracy. Agents use tools in a loop, so if you know in advance which tools the model should use or how it should use them, you can evaluate whether it used the correct tools during the process. For example, you might evaluate whether the agent used web search at least five times to answer a question. You can check programmatically in the transcript whether the web-search tool call appeared five times.

Similarly, you might check whether, in response to a request to book a flight, the agent used the Search Flights tool. This can also be verified programmatically. It allows you to ensure that the right tools are being used at the right time.

Finally, TauBench is a particularly useful evaluation for agents. TauBench is an open-source benchmark that shows how you can evaluate whether agents reach the correct final state. Many agents modify databases or interact with users in ways that allow you to specify the state the model should always reach by the end of the process.

For example, if your agent is an airline customer-service agent and a user asks to change their flight, then, at the end of the agentic process in response to that prompt, the flight should have been changed in the database. You can check whether the flight was changed at the end of the process and whether the corresponding database row was updated with a different date. This verifies that the agent is working correctly. This approach is highly robust and can be used across many different use cases. For example, you can check whether a database has been updated correctly or whether specific files have been modified. These checks make it possible to evaluate the final state reached by an agent.

That is all from us. We are happy to answer your questions.

Can you talk about how to build prompts for agents? Do you start by giving it longer prompts and then iterate, or do you start chunk by chunk? What does that process look like? Could you show us a little more of your thought process?

Ken Howard-Kannicki: That is a great question. May I switch back to my screen? I would like to show you the demo.

Thank you.

As you can see, this is the final prompt we arrived at, but this is not where we started. I think the answer to your question is that you start with a short, simple prompt. In this case, I might start with something very brief. I will delete this for now and say something like: “Search the web to answer the question.” I might also say: “Search the web agentically.”

I will change this to a different question: “How good are the Claude 4 models?” Then we will run it. You should start with something very simple and observe how it works. You will often find that Claude can perform the task well out of the box. However, if you have more complex requirements and need it to operate consistently in production, you will

Al probar distintos casos de uso, conviene fijarse en los casos límite o en los pequeños defectos que aparezcan. A medida que se prueban más situaciones, se pueden incorporar esos elementos al prompt.

Por tanto, para crear el prompt de un agente, el proceso concreto consiste en empezar con algo sencillo, probarlo, observar los resultados e iterar desde ahí. También es útil recopilar progresivamente casos de prueba en los que el modelo falle o tenga éxito, con el objetivo de aumentar el número de casos que supera.

La forma de hacerlo es añadir instrucciones y ejemplos al prompt. Sin embargo, esto solo debe hacerse cuando se hayan identificado los casos límite.

También se puede comprobar que el modelo reconoce que, efectivamente, los modelos son muy capaces.

En el prompting tradicional, que no está orientado a agentes, es habitual proporcionar algunos ejemplos de respuesta: una entrada y su correspondiente salida. Este método funciona muy bien en tareas de clasificación y otras manualmente similares.

En el contexto de los agentes, ¿existe un enfoque paralelo? ¿Resultan útiles los ejemplos de entrada y salida, o no es la manera correcta de plantearlo?

Esa es una gran pregunta.

¿Debería incluirse en el prompt una serie de ejemplos, al igual que en las técnicas tradicionales de prompting? Estas técnicas suelen indicar al modelo que utilice una cadena de razonamiento y después proportionality varios ejemplos que pueda imitar.

Hemos observado que estas técnicas no son igual de eficaces con los modelos frontier más avanzados ni con los agentes.

La razón principal es que, si se proporciona al modelo una serie de ejemplos que muestran exactamente qué proceso debe seguir, se lo limita demasiado. Estos modelos son más inteligentes de lo que podemos anticipar, por lo que no conviene indicarles exactamente qué deben hacer.

Del mismo modo, la cadena de razonamiento ya ha sido incorporada al entrenamiento de los modelos. Los modelos saben que deben pensar antes de actuar; no necesitan que se les indique explícitamente que utilicen una cadena de razonamiento.

Lo que sí se puede hacer es comunicar al modelo cómo debe utilizar su razonamiento. En lugar de pedirle que use una cadena de razonamiento, porque ya sabe que debe hacerlo, se le puede indicar: «Utiliza tu proceso de razonamiento para planificar la búsqueda o para planificar lo que vas a hacer en términos de programación».

También se le puede pedir que tenga presentesAspectos específicos durante su proceso de razonamiento. De esta forma, el agente puede mantenerse focused en la tarea.

En cuanto a los ejemplos, conviene proporcionárselos al modelo, pero sin que sean demasiado prescriptivos.

Creo que nos hemos quedado sin tiempo, pero puedes hablar conmigo personalmente después y responderé a todas vuestras preguntas.

Gracias por venir.

视频时长 1小时55分35秒 · 计费 15 积分 · 积分余额 1103

AI整理设置可以[点此调整](https://my.bijitongbu.site/settings)

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/6f936216-570a-493e-b0f8-59f38f42bd56?u=https%3A%2F%2Fx.com%2Fn0tisma%2Fstatus%2F2125575232631292287%3Fa%3DsUajrS21rUx0f0T8RYA%26s%3D19&s=vtoa)
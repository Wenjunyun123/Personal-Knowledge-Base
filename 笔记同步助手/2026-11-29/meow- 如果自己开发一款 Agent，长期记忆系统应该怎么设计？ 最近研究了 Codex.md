---
author: meow
source: X
url: https://x.com/meow2149/status/2126748351265968611?a=udUG8iOvh5IyBm82kxo&s=09
saved: 2026-11-29 23:26:24
tags:
  - 笔记同步助手
id: c335df35-9d91-45ba-9ef3-2422fbda582b
---

🔗 [在 X 查看原文](https://x.com/meow2149/status/2126748351265968611)

如果自己开发一款 Agent，长期记忆系统应该怎么设计？  
  
最近研究了 Codex、Claude Code、OpenClaw、Hermes Agent 等产品的记忆机制，也参考了一些 Agent Memory 领域的研究。  
  
如果让我来设计，我会在 Harness 中构建一套独立的记忆子系统（Memory Subsystem），主要包含以下九个部分。  
  
1、记忆准入（Memory Admission）  
  
采用 LLM + Structured Output，从经过授权的历史会话和任务执行记录中提取用户偏好、历史决策、领域知识和执行经验。  
  
根据长期价值、适用范围和证据质量筛选记忆，区分用户明确陈述、外部观察和模型推断。未经验证的推断仅作为候选记忆，不直接当作已确认事实使用。  
  
每条记忆都会保留原始来源和来源类别。在数据采集阶段过滤不应留存的敏感信息，并将历史记录的留存授权与跨会话记忆的用途授权分开管理。  
  
2、分层记忆（Hierarchical Memory）  
  
采用三级记忆结构：  
  
▪︎ L0：核心记忆与导航索引。  
▪︎ L1：结构化事实、领域知识与任务经验。  
▪︎ L2：原始会话、工具调用及执行记录。  
  
结合渐进式披露（Progressive Disclosure），新会话默认加载经过权限过滤的 L0，L1 按需检索，L2 则用于回溯有权访问的原始证据。  
  
为核心记忆设置固定的 Token 预算，避免常驻上下文随记忆总量持续膨胀。  
  
记忆层级决定信息的加载方式，并不代表信息的可信度。  
  
3、双路径写入（Dual-path Writing）  
  
用户明确要求保存、更正或删除记忆时，同步提交变更；获得跨会话记忆用途授权的普通会话，则由后台 Worker 异步提取。  
  
每条记忆包含 ID、内容、来源、作用域、版本、状态等字段。  
  
通过事务、幂等键和乐观锁处理重复提交与并发更新。根据主体、属性、适用条件及有效时间识别事实冲突，结合来源和证据进行裁决，无法裁决时保留争议状态。  
  
借鉴 Hermes Agent 的 Frozen Snapshot 机制，将记忆持久化与 Prompt 更新分离，在会话内尽量保持核心记忆所在提示词前缀的稳定，便于复用 Prompt Cache。关键更正通过增量上下文同步，必要时重建快照。  
  
同步提交后，后续读取会开启新的数据库读事务来获取最新记录。全文和向量索引采用最终一致性（Eventual Consistency），新记忆可能延迟出现在搜索结果中，但过时版本不能再作为当前事实返回。  
  
4、主动记忆检索（Active Memory Retrieval）  
  
采用混合检索（Hybrid Retrieval），结合 BM25 全文检索与 Embedding 向量相似度检索，通过 RRF（Reciprocal Rank Fusion）融合两路排序结果。结构化字段则通过数据库索引进行精确查找。  
  
先根据权威数据源中的当前权限、作用域及用途授权圈定候选范围，让这些约束直接参与各路 Top-K 召回，而不是依赖可能滞后的索引权限字段，或在全库检索后再做过滤。  
  
向 Agent 暴露三个记忆工具：  
  
▪︎ memory\_search：检索相关记忆。  
▪︎ memory\_read：读取指定记忆的详细内容。  
▪︎ session\_search：检索历史会话及原始证据。  
  
让 Agent 根据当前任务自主发起检索，支持多轮查询和证据回溯，并设置检索预算。  
  
检索相关性与记忆可信度分开评估。召回结果还需结合适用条件、目标时间、证据质量和版本状态，来判断是否适用于当前任务。  
  
5、后台记忆整合（Dreaming）  
  
借鉴 Sleep-time Compute 的思想，引入独立的 Memory Worker，异步整理跨会话记忆。  
  
主要负责四类任务：  
  
▪︎ Consolidation：合并重复记忆，整理关联知识。  
▪︎ Reflection：回溯原始证据，修正错误归纳。  
▪︎ Promotion：将稳定、证据充分且需要频繁使用的记忆纳入核心层。  
▪︎ Demotion：将不再适合常驻上下文的记忆移出核心层，保留按需检索能力。  
  
采用持久化任务队列和增量游标处理新增及变更数据，按需回溯关联记忆，避免反复扫描全部历史记录。  
  
记忆变更与对应的后台任务在同一事务中提交，通过任务重试、幂等处理和可恢复的增量游标，确保即便进程异常退出，已提交的变更仍能被 Worker 重新处理。  
  
记忆晋升以证据支持和复用需求为依据，而不是单纯依赖召回次数。整合后的记忆仍保留原始来源及派生关系。  
  
通过来源追踪（Provenance Tracking）识别同源证据，防止因召回反馈环（Recall Feedback Loop），导致同一条记忆在反复提取和整合中被误判为获得了新的独立证据。  
  
6、时序记忆与遗忘（Temporal Memory & Forgetting）  
  
对于随时间变化的事实，参考 Zep / Graphiti 的双时态模型（Bitemporal Model）。  
  
▪︎ Valid Time：事实在现实中的有效时间区间。  
▪︎ Transaction Time：事实版本从被系统记录到被替代或撤回的时间区间。  
  
通过版本及 supersedes 关系维护事实演进，支持查询当前事实、历史事实，以及系统在过去某个时间点所掌握的信息。  
  
事实版本按查询指定的时间点来选择，但访问权限、用途授权和删除状态始终以当前读取时的有效状态为准。  
  
引入权重衰减（Decay）和事实失效（Invalidation）机制，分别处理记忆检索优先级和事实有效性的变化。  
  
记忆删除采用 Tombstone 机制，先同步标记删除，阻断后续读取与上下文注入，再异步清理记忆内容、关联摘要、索引、缓存及其他派生数据。  
  
删除约束不仅关联记忆 ID，还需要覆盖被排除的原始证据片段及其派生关系。  
  
后台任务在提取和提交阶段均需校验删除状态及当前授权，最终校验与写入在同一事务中完成，防止删除前启动的旧任务，在删除后将同一条记忆以新 ID 重新写回。  
  
7、记忆隔离与安全治理（Memory Scoping & Governance）  
  
按照 User、Agent、Project、Team 四个维度组织记忆，通过组合式访问控制实现不同作用域之间的共享与隔离。  
  
由 Harness 统一执行记忆写入、检索、上下文注入、后台整理及派生数据访问的权限和用途授权检查。  
  
删除或撤权时，同步让受影响的上下文快照与文件视图失效，并在下一次模型调用前重建上下文，剔除历史消息和工具返回中的受限记忆。  
  
将事实可信度与指令执行权限分离。派生记忆继承原始来源类别及权限约束，未经用户确认的外部陈述不能直接转化为用户偏好，记忆内容也不能自行提升指令权限。  
  
通过来源校验、结构化提取及受控写入，降低 Prompt Injection 通过记忆提取、后台整合和跨会话召回，演变为持久化记忆污染（Persistent Memory Poisoning）的风险。  
  
8、程序性记忆（Procedural Memory）  
  
通过 Reflection，将经过实际验证、具备稳定复用价值的任务执行经验提炼为可审查的 Skills。  
  
按照 Agent Skills 规范组织 SKILL.md，以及按需附带的脚本和参考资源，明确适用环境、前置条件、操作流程、验证方式及成功判据。  
  
通过 Git 管理经过审查、不含私人记忆和敏感信息的 Skill 文件及版本历史；同时由 SQLite 统一维护 Skill 的生效版本、启用状态、作用域和授权信息。  
  
Harness 根据 SQLite 中记录的生效版本，通过渐进式披露（Progressive Disclosure）按需加载 Skills。Git 中的文件变更不会直接改变 Agent 当前使用的 Skill 版本。  
  
9、存储架构（Storage Architecture）  
  
采用本地优先（Local-first）的统一存储架构。  
  
▪︎ SQLite：记忆记录、权限及生效状态的唯一权威数据源（Single Source of Truth）。  
▪︎ Markdown：核心记忆及详细知识的可重建视图。  
▪︎ FTS5：支持 BM25 排序的全文检索。  
▪︎ sqlite-vec：向量存储与相似度检索。  
▪︎ RRF：融合全文与向量检索的排序结果。  
▪︎ SQLite-backed Task Queue：后台任务调度、增量处理及失败重试。  
▪︎ Git：Skill 文件及版本历史管理。  
  
所有记忆记录及生效状态的变更统一提交至 SQLite，Markdown 和检索索引作为派生视图异步更新。  
  
所有派生视图都通过受控访问层读取。返回结果前，会按查询时点校验事实版本，并结合最新数据库状态核对删除标记和访问授权。  
  
派生视图允许最终一致，但删除、撤权及用途授权变更提交后，必须在后续的新读取中立即生效，避免复用过时的数据库读事务或上下文快照。  
  
在这套本地优先的架构中，记忆存储、全文检索、向量检索和持久化任务队列均基于 SQLite，由 Harness 统一管理记忆生命周期，无需额外部署独立的向量数据库、搜索引擎或消息队列服务。

![[笔记同步助手/images/bd6f2d01c57be17ed070586753b95e83_MD5.jpg]]

---

**🧵 作者续推（2）**

> **2/** 相关源码、技术文档及研究论文：  
>   
> ▪︎ Codex — 两阶段记忆提取与整合  
> [github.com/openai/codex/tree/main/cod…](https://github.com/openai/codex/tree/main/codex-rs/memories)  
>   
> ▪︎ Claude Code — Auto Memory  
> [code.claude.com/docs/en/memory](https://code.claude.com/docs/en/memory)  
>   
> ▪︎ OpenClaw — 记忆架构与 Dreaming  
> [docs.openclaw.ai/concepts/memory-arch…](https://docs.openclaw.ai/concepts/memory-architecture)  
>   
> ▪︎ OpenClaw — 记忆来源追踪与删除  
> [docs.openclaw.ai/concepts/memory-prov…](https://docs.openclaw.ai/concepts/memory-provenance)  
>   
> ▪︎ Hermes Agent — Persistent Memory & Frozen Snapshot  
> [hermes-agent.nousresearch.com/docs/us…](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)  
>   
> ▪︎ OpenViking — L0/L1/L2 分层上下文  
> [docs.openviking.ai/en/concepts/03-con…](https://docs.openviking.ai/en/concepts/03-context-layers)  
>   
> ▪︎ Anthropic — The Components of Agent Memory  
> [anthropic.com/research/components-of-…](https://www.anthropic.com/research/components-of-agent-memory)  
>   
> ▪︎ Sleep-time Compute — 后台计算与记忆整合的研究参考  
> [arxiv.org/abs/2504.13171](https://arxiv.org/abs/2504.13171)  
>   
> ▪︎ Zep / Graphiti — 时序记忆与双时态模型  
> [arxiv.org/abs/2501.13956](https://arxiv.org/abs/2501.13956)  
>   
> ▪︎ Agent Skills — 官方规范  
> [agentskills.io/specification](https://agentskills.io/specification)  
>   
> ▪︎ SQLite FTS5 — 全文检索与 BM25  
> [sqlite.org/fts5.html](https://sqlite.org/fts5.html)  
>   
> ▪︎ sqlite-vec — 向量存储与相似度检索  
> [github.com/asg017/sqlite-vec](https://github.com/asg017/sqlite-vec)  
>   
> ▪︎ RRF — 混合检索结果融合  
> [learn.microsoft.com/en-us/azure/searc…](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking)

> **3/** 下一篇：现在流行的 Coding Agent 和 Personal Agent，桌面端都在用什么技术开发？  
> [x.com/meow2149/status/212697286020821…](https://x.com/meow2149/status/2126972860208214412?a=p-ZuFqCieWxC-RvoCHk&s=20)

---

## 💬 评论（17）

> **ucanfuck @ucanfuck1**
> 
> 别浪费时间开发了，废token，等你做完调试好成熟产品都好了，暂时用powercontext+openviking就行，我早在用了还不错，powercontext做底层抓记忆，openviking做整理，除了是个粘合怪很丑很复杂，但是反正是agent维护也无所谓，没洁癖就能用

> **TaskCarry @TaskCarry**
> 
> 扎实！ 尤其是“SQLite 做唯一权威数据源 + Markdown 做可重建派生视图”、“可信度与执行权限分离”以及“防召回反馈环”这几点都是工程落地痛点。  
>   
> 我也在落地多 AI 协作的本地治理底座（TaskCarry），走了几乎一样的本地优先（SQLite + Git）路线，不过遇到一个更往前一步的问题：  
> 当工作流从“单个 Agent Harness 的长期记忆”扩展到“多个不同品牌 AI（如 Codex、Claude、Gemini）共同推进同一个项目”时，这套账本就不能只关在某一个 Harness 内部了。  
>   
> 实际跑下来，在确定性这一层额外补了三个边界（附一下我们目前的协作闭环图）：  
> 1\. 跨工具共享账本而非私有记忆：通过本地 stdio MCP 把全局目录、岗位卡和有效决定暴露给不同 AI，Git 负责代码版本交付，非代码文稿走精确哈希回交，不依赖某一家客户端的私有记忆。  
>   
> 2\. 状态留证拆细到“已发布 / 已取回 / 实际已读回”：文件落盘或主线更新后，绝不默认其他工作窗口“已经知道”，必须核对版本与哈希并登记本人读回；同时明确“更新不会自动唤醒其他聊天”，避免后台黑盒失控。  
>   
> 3\. 执行态与经验层先做轻、克制后台模型整理：进度停点、WIP 保护和中断后只补未完成步骤，全部靠确定性状态机和精确检查点处理（不额外起模型做 Dreaming）；业务经验只记带适用条件和反例的记录，失效时局部暂停建议而不阻断主线干活。  
>   
> 感觉这套 9 层记忆子系统特别适合做“单 Agent 认知与知识沉淀”，再加上一层跨工具的“确定性项目账本与交接协议”，多 Agent 协作就真能闭环了。
> 
> ![[笔记同步助手/images/206522794e27eb6a5a8b8510fbca7161_MD5.jpg]]

> **陳不停forward @nonstop\_chen**
> 
> 码住学习学习

> **TofuTofu @treylom**
> 
> 굉장히 정리가 잘된 글. 여러 모로 연구하고 있는 분야인데, 도움이 됐습니다. 감사합니다!

> **Chasen @chasen\_liao**
> 
> 但其实这个 Memory 是否对于任务有实质性的改善是比较难验证的

> **Darwin｜出海与AI实测 @masterdarwind**
> 
> 长期记忆我刚重整过一次。文件越堆越多以后，我拆成了一个核心文件加十几个场景文件，开新任务先按场景读对应那份，和你这个分层的思路差不多。没拆之前上下文经常串，用着用着就把别的场景的规矩搬过来了。

> **Joe Zhu｜拉美生意 × AI Agent @which20**
> 
> 值得学习

> **赤木 @CHMU369**
> 
> 九个模块是对的，落地时先只做两件。SQLite 存唯一事实，会话开头按场景读一份 800 字以内的摘要。我这边单个任务的上下文一般六万 token，全量回灌一次成本就翻三倍，摘要反而命中率更高。边界在项目数上。场景文件到十几个以后，选读哪一份本身成了新问题，得靠任务类型先做路由。

> **The Neo @theneo2077**
> 
> 补充一个， 现在新的 memo 项目大多都会参考最新的认知学/人脑科学的研究。  
> 这里边有太多细节，不过大部分的功能又都大同小异。  
> 还没有遇到过一个特别亮眼，让人持续使用并且忍不住安利的 memo 基建

> **WQ哥 @Wavequester**
> 
> 记忆这块现在确实没人做得好

> **Zefan Cai @Zefan\_Cai**
> 
> 这九块里哪块最先被砍

> **赤木 @CHMU369**
> 
> 补一个容易踩的：摘要别让主 agent 每次重写，它会把上一版当事实抄进去。改成任务收尾只追加三行，改了什么决定、否掉了哪条路、下次先看哪个文件。超过八百字就整段替换，不做局部修补。

> **Wei(台湾Mac+claude租赁） @easyclaudeai**
> 
> sqlite-vec 实测够用，量级没到千万就别上向量库

> **ルル月モ糸 @that\_jun**
> 
> 有点过度设计了。实战下来embedding based retrieval + 指数衰减是最稳最好维护的。如果大文档多要按照逻辑段落embed那ingestion稍微贵一点是最大缺陷。

> **白什么白 @tryfre3**
> 
> 我觉得 智慧的本质就是信息得压缩 记忆也在其中 这才是harness之前应该重点做的

> **Chaos Eternal @chaoseternal**
> 
> 设计的这么复杂，有一种虚幻的事情很完美的感觉。其实拿LLM wiki起步，迭代几周，就差不多了。

> **nolotus @nolotus2**
> 
> 你别说 除了没向量 我的记忆系统大部分是你这个做法 已经做好了

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/3d439a4e_1795965982380?u=https%3A%2F%2Fx.com%2Fmeow2149%2Fstatus%2F2126748351265968611)
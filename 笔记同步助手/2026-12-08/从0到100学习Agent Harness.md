---
author: A Agent by CAT
source: X
url: https://x.com/jasonbuildai/status/2129495172031647916?a=_WdIbTsqPWGG8YEVikE&s=19
saved: 2026-12-08 00:00:48
tags:
  - 笔记同步助手
id: 3ef64886-1312-4784-ba60-d89cacd061ab
---

![[笔记同步助手/images/46227f3911b31a7a7cfde6b81f6dcbd5_MD5.jpg|cover]]

阅读以下内容时我建议大家先去阅读上一篇文章"一文讲清楚Agent,harness,runtime三者关系",统一Harness系统的认知, 有利于理解下面的内容。

有很多人会把Durable Execution还有control plane以及eval等概念平行引入一个Agent harness系统中，容易把一个agent系统的架构变得十分复杂。

我们这里是为了理解Harness系统而拆分， 因此我建议以上一篇文章讲解的五层架构去拆分一个agent系统。

## 一、学习目标

很多人一开始去学习什么langchain,spring AI,这些不能算走错,就比如说想学习harness先去猛学了一个月RAG,这些技能也许以后会用到,甚至可能相当重要,却背离了初衷.

学习一个Agent Harness系统是为了彻底掌握 Agent、Harness、Runtime、Execution Environment 和 Infrastructure 的架构设计与工程实现能力。

一个生产级 Agent Runtime Platform(说生产级显得很厉害,实际上意思就是一个完整项目)，至少具备以下能力：

1.理解 Agent 与 Harness 的关系，能够设计和实现完整的 Agent Harness。

2.理解 Agent Runtime 的运行机制，管理 Agent Run、生命周期和执行状态。

3.能够构建 Execution Environment，为 Agent 提供安全、隔离的执行空间。

4.理解 Infrastructure，能够管理和利用底层计算、网络、存储等资源。

5.掌握 Durable Execution、Observability 等可靠性工程能力。

6.能够将上述模块整合为完整的 Agent Platform。

## 二、首先建立整体架构认知

学习过程中，我个人建议始终按照以下架构理解 Agent 系统(跟上一篇帖子的内容是一致的)。

1\. Agent = LLM + Harness

Agent 是围绕目标，根据环境和反馈持续决策、行动的工作系统。

LLM 负责理解、推理和决策，Harness 负责组织 Agent Loop、工具调用、上下文管理和行为约束。

2\. Runtime：Agent 如何可靠运行

Runtime 为 Agent Run 提供执行管理能力，负责生命周期、状态管理、任务调度、并发控制、异常恢复和资源管理。

3\. Execution Environment：Agent 在哪里执行

Execution Environment 为 Runtime 提供实际执行命令、操作文件和使用资源的环境。

4\. Infrastructure：底层资源从哪里来

Infrastructure 为 Execution Environment 提供底层计算、网络、存储和 GPU 等资源。

![[笔记同步助手/images/d219b70a7e87b3c955223d954af282a2_MD5.jpg]]

## 三、学习路线与项目安排

我非常非常推荐从有影响力的GitHub项目中直接学习,而不是去付费购买一堆韭菜项目+一堆AI文档.

推荐项目分为两个等级：

1.重点项目： 必须深入研究架构、核心源码和执行流程。

2.推荐项目： 用于专项补充和横向对比，不要求全部深入研究。

![[笔记同步助手/images/98aaacc446106d2e2349ebd6128e47ad_MD5.jpg]]

· 学习方向：Agent / Harness ｜ 重点项目：Pi、Codex CLI ｜ 推荐项目：OpenCode、DeepSeek Harness

· 学习方向：Runtime ｜ 重点项目：OpenHands、OpenClaw、Temporal、OpenTelemetry ｜ 推荐项目：Hermes、Langfuse

· 学习方向：Execution Environment ｜ 重点项目：E2B Runtime ｜ 推荐项目：Firecracker、OpenSandbox

· 学习方向：Infrastructure ｜ 重点项目：重点掌握基础设施架构与资源管理 ｜ 推荐项目：Kubernetes

## 四、第一部分：Agent / Harness

学习目标

理解 Agent = LLM + Harness 的核心思想，掌握 Agent Loop、工具调用、上下文管理、记忆、权限,Subagent协作和插件化架构。

1\. 重点项目：Pi

GitHub：\[https://github.com/earendil-works/pi\](https://github.com/earendil-works/pi)

项目定位： Minimal Agent Core

学习目标：

理解 Agent 的最小运行机制，能够独立实现一个支持 Tool Calling、Streaming、Session 和 Context Compaction 的 Agent Core。(除了agent核心,PI的也压缩机制和会话数机制也非常值得学习)

2\. 重点项目：Codex CLI

GitHub：\[https://github.com/openai/codex\](https://github.com/openai/codex)

项目定位： Production Coding Harness

学习目标：

理解生产级 Coding Agent 的 Harness 设计，以及工具执行、权限管理、Sandbox 和通信协议。

3\. 推荐项目

OpenCode

GitHub：\[https://github.com/anomalyco/opencode\](https://github.com/anomalyco/opencode)

研究重点：模块化 Harness、Session、Tool Registry、Provider、Permission、Plugin。

DeepSeek Harness

GitHub：\[https://github.com/deepseek-ai/deepseek-harness\](https://github.com/deepseek-ai/deepseek-harness)

研究重点：Cordis Plugin Architecture、Service、Event、Plugin Lifecycle、Profile / Bundle。

推荐项目的主要价值是补充模块化和插件化 Harness 的架构设计，不要求重复深入研究 Pi 和 Codex CLI 已经覆盖的内容。

## 五、第二部分：Agent Runtime(非常重要)

学习目标

理解 Runtime 如何管理 Agent Run，掌握执行生命周期、状态管理、任务调度、并发控制、异常恢复和持久化执行。

重点回答：

\- Agent Run 如何创建和销毁？

\- Runtime 如何管理多个 Agent Run？

\- Runtime 如何管理执行状态？

\- 如何处理并发、取消、超时和异常？

\- 如何恢复中断或崩溃的任务？

\- 如何实现全链路可观测性？

\- 如何管理多个 Runtime 和执行资源？

1\. 重点项目：OpenHands

GitHub：\[https://github.com/OpenHands/software-agent-sdk\](https://github.com/OpenHands/software-agent-sdk)

项目定位： Agent Server / Event-driven Runtime

学习目标：

理解如何通过服务端管理多个 Agent、Conversation 和执行任务，掌握 Agent Runtime 的基本架构。

2\. 重点项目：OpenClaw

GitHub：\[https://github.com/openclaw/openclaw\](https://github.com/openclaw/openclaw)

学习目标：

理解 Agent 如何从单个执行进程扩展为平台化系统，掌握 Gateway、Session Routing 和多 Agent 管理机制。

特别关注：

Control Plane 如何管理 Agent、Session、Task 和 Runtime。

3\. 重点项目：Temporal

GitHub：\[https://github.com/temporalio/temporal\](https://github.com/temporalio/temporal)

学习目标：

理解 Durable Execution，解决 Agent 长时间运行、进程崩溃、任务恢复、重试和状态一致性问题。

注意：Temporal 是通用 Durable Workflow Engine，不是专门的 Agent Runtime。

4\. 重点项目：OpenTelemetry

文档：\[https://opentelemetry.io/docs/\](https://opentelemetry.io/docs/)

项目定位： General Observability Infrastructure

学习目标：

能够追踪一次完整的 Agent Run，从用户输入、模型请求、工具调用到执行环境和最终结果。

5\. 推荐项目

Hermes Agent

GitHub：\[https://github.com/NousResearch/hermes-agent\](https://github.com/NousResearch/hermes-agent)

研究重点：Persistent Memory、Skills、Context Compression、Cron、Subagent、Execution Backend。

Langfuse

文档：\[https://langfuse.com/\](https://langfuse.com/)

研究重点：LLM Trace、Generation、Token Usage、Prompt Management、Evaluation。

推荐项目主要补充 Persistent Agent 和 LLM 专项可观测性。

## 六、第三部分：Execution Environment(是偏向底层的，投入时间可以少一些)

学习目标

理解 Runtime 与实际执行环境之间的关系，掌握 Process、Container、Sandbox 和 MicroVM 的工程实现。

1\. 重点项目：E2B Runtime

GitHub：\[https://github.com/e2b-dev/runtime\](https://github.com/e2b-dev/runtime)

项目定位： Cloud Sandbox Infrastructure

学习目标：

理解如何构建 Sandbox Service，为不同 Agent Run 提供独立、安全、可管理的执行环境。

2\. 推荐项目

Firecracker

GitHub：\[https://github.com/firecracker-microvm/firecracker\](https://github.com/firecracker-microvm/firecracker)

研究重点：MicroVM 架构、虚拟化、资源隔离、VM Lifecycle。

OpenSandbox(国产之光)

GitHub：\[https://github.com/opensandbox-group/OpenSandbox\](https://github.com/opensandbox-group/OpenSandbox)

研究重点：Sandbox Backend 抽象、统一 API、多种执行环境适配、资源生命周期管理。

## 七、第四部分：Infrastructure(不是特别重要，但是实际开发中会经常用到)

学习目标

理解 Execution Environment 所依赖的底层资源，建立从 Agent Runtime 到云基础设施的完整认知，项目可以去了解一下K8S的架构，不用看源码，只要去理解它如何为 Agent Platform 提供资源调度和容器管理能力。

能够回答以下问题就差不多了：

\- 1.Agent 的执行资源从哪里来？

\- 2.Container 和 VM 如何依赖底层计算资源？

\- 3.Kubernetes 如何管理执行资源？

\- 4.网络和存储如何为 Sandbox 提供支持？

\- 5.GPU 如何分配和管理？

\- 6.多个 Agent 如何共享基础设施资源？

\- 7.Runtime 如何请求执行资源？

\- 8.Execution Environment 如何基于容器或虚拟机创建？

\- 9.Sandbox 如何获得 CPU、Memory、Network 和 Storage?

\- 10.多个 Agent Run 如何共享底层基础设施？

\- 11.基础设施故障如何影响 Agent Runtime?

## \- 八、学习研究方法

![[笔记同步助手/images/ef83a9e6f1339bf83a309c1938fbf744_MD5.jpg]]

我建议使用同一套研究方法，先画出整体架构图，识别核心模块、依赖关系和职责边界。再从用户输入开始，追踪完整执行链路： User Input → Agent → Harness → Agent Run → Runtime → Execution Environment → Infrastructure最后重点学习自己目标的部分，过程中一定要注意使用AI,(我建议固定稳定版本+深入源码学习，因为这些项目绝大多数都在继续开发中)

## 九、最终学习主线

重点项目

Pi → Codex CLI → OpenHands → OpenClaw → Temporal → E2B Runtime → OpenTelemetry

推荐项目

OpenCode、DeepSeek Harness、Hermes、Langfuse、Firecracker、OpenSandbox、Kubernetes

我们的目标不是阅读尽可能多的项目，而是通过少数重点项目建立完整的架构认知，通过推荐项目补充专项知识，最终能够独立构建生产级 Agent Harness & Runtime Platform。

后面我会开源一个自己开发的harness项目，目前已经20万行代码，1500个commit了，进度80%，大家可以关注一波，可以在此基础上二开。

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/cf_8c6cd90b-0662-47c8-8648-652ded0c58af?u=https%3A%2F%2Fx.com%2Fjasonbuildai%2Fstatus%2F2129495172031647916)
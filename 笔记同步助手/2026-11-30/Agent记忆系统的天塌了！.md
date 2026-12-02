---
author: GeekTechs
source: AI整理 - 视频号
url: https://weixin.qq.com/sph/A6kDgDamFW
saved: 2026-11-30 07:49:05
tags:
  - 笔记同步助手
id: ebdb6f11-b2eb-4d46-b090-fc95ba538d18
---

# Agent记忆系统的天塌了！

## Agent记忆系统的天塌了！

最简单的 RAG 吊打四大主流记忆系统，数据写入速度最高快 83 倍！

研究人员证明，简单、低级的 RAG 击败了复杂的 Agent 记忆系统，而且运行速度快 83 倍。

他们构建了 **RAW-RAG**：

-   没有知识图谱
-   没有 LLM 摘要
-   没有事实提取
-   没有记忆突变
-   只是将原始、未经处理的聊天记录切分成 256 个 Token 的块
-   放入平面向量索引
-   再用基础的重排序器进行过滤

随后，RAW-RAG 与目前最大的 Agent 记忆系统——MemO、MemOS、EverMemOS 和 Memora——在四个主要基准测试中对决。

结果是：**复杂的 Agent 记忆系统竟然输给了最原始的 RAG！**

更尴尬的是，MemO 关闭记忆更新和删除功能后，表现仍然不及 RAW-RAG。

### RAW-RAG 与 Agent 记忆系统的架构差异

#### Memora

Memora 的记忆处理流程包括：

1.  **构建**：对记忆条目进行抽象与分段
2.  **存储**：建立隐式记忆图谱
3.  **状态与召回**：更新工作状态、预算和策略，并生成最终答案

其处理内容包括：

-   回答“在北京吃什么？”
-   根据群体相对策略更新
-   根据群体相对短缺更新状态与预算

#### EverMemOS

EverMemOS 会把对话内容组织为多层记忆结构：

-   **Value**：用户偏好，例如“我喜欢辣味面条”
-   **MemCell**：记忆单元
-   **Portrait**：用户画像
-   **Episode**：情节
-   **Incremental MemScenes**：增量记忆场景
-   **Profile**：个人档案

例如：

> 我下周要去北京。

系统会将其关联到“北京之旅”和“饮食偏好”等记忆场景中。

#### RAW-RAG

RAW-RAG 保留原始对话，并将其切分为对话块，经过嵌入后写入向量索引。检索时，系统先通过 Top-k 获取候选内容，再使用重排序器筛选，最后交给 LLM 生成答案。

例如：

> 我下周要去北京。  
> ——那你会试试特色面条吗？  
> ——也许我可以试试一些面条。

这些原始对话能够保留用户偏好和事件信息，直接用于回答“在北京吃什么？”等问题。

### 相关研究

**Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought**

作者：

-   Zhengye Bao
-   Shengtao Zhang
-   Haokai Zhang
-   Shiqi Lou
-   Muning Wen
-   Minnan Luo

项目地址：  
[https://github.com/Litnaeb/RAW-RAG](https://github.com/Litnaeb/RAW-RAG)

#### 摘要

LLM Memory 被广泛用于长期对话理解。现有的 Agentic Memory 系统通常会采用记忆突变、结构化组织、学习式检索策略或其他复杂操作。

但这些复杂性是否总是必要的？

研究团队提出 **RAW-RAG**：这是一个朴素的基础方案，使用稠密检索和重排序器，从原始历史记录中检索证据，再交给 Reader LLM 生成答案。

在 **LoCoMo、LongMemEval、MEME 和 MemoryAgentBench** 四个基准测试中，RAW-RAG 在 7 组“基准测试—模型”设置中的 6 组里排名第一。

相较于对比对象中最强的 Agentic Memory 系统，RAW-RAG 的成绩高出 **0.13～5.53 个百分点**。

#### 为什么原始历史检索仍然具有竞争力？

证据分析显示，RAW-RAG 对必要证据的**更高覆盖率**，可以抵消其对证据**利用率较低**的问题。

这里的有效证据不仅包括答案中的具体值，还包括推导答案所需的关系和依赖路径。

即使完整访问经过转换的记忆存储，其准确率与直接使用原始证据之间仍然存在差距。这说明：

> 保留原始信息非常重要。

这些发现质疑了复杂 Agentic Memory 在所评测对话任务中的必要性，并确立了朴素 RAG 作为不可忽视的基础方案。

### 对比结果

在 7 组设置下，整体准确率对比对象包括：

-   RAW-RAG
-   MemOS
-   Memora
-   BEAM-1M

同时还会比较各系统的**数据写入成本（Ingestion Cost）**。

**复杂的 Agent 记忆系统竟然输给了最原始的 RAG！**

![[笔记同步助手/images/2f08a430e6c8d93a7399be1893d67058_MD5.jpg|Image]]

![[笔记同步助手/images/d714877929ae3878f72748db6ceaffee_MD5.jpg|Image]]

识别 2,802 字 · 本次计费 0 积分 · 积分余额 1081

AI整理设置可以[点此调整](https://my.bijitongbu.site/settings)

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/d5a019c6-a0d8-41d5-9c38-c2ba4a2de95c?u=https%3A%2F%2Fweixin.qq.com%2Fsph%2FA6kDgDamFW&s=vtoa)
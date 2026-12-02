---
author: 百工蜂AI
source: AI整理 - 视频号
url: https://weixin.qq.com/sph/AHlCfxdQEb
saved: 2026-12-02 11:09:03
tags:
  - 笔记同步助手
id: 4c692b17-5971-471e-bd8f-072b56d081fa
---

# 同一个问题问AI,两个答案差15%。不是AI笨,是它不知道你们公司的「营收」到底怎么算。

## 同一个问题问 AI，两个答案差 15%：不是 AI 笨，是它不知道你们公司的「营收」到底怎么算

连上数据库，51 个业务词自动生成一张图。

AI 再回答业务问题时，会先查阅这份“说明书”，再写 SQL。实测中，答案会自带 SQL 和步骤，方便溯源。

### 同一个「营收」，答案差 15%

英文回答示例：

> Total revenue was 172,261,341.20, calculated as the sum of quantity × unitprice over all 70,510 invoice lines in sales. Invoice lines. This is net sales revenue excluding tax; it exactly matches the sum of amount excluding tax across Customer Invoice rows in sales. Customer transactions, and no credit notes exist to net out. Tax-inclusive (gross) sales total 198,043,439.45 if that figure is needed instead.

对应 SQL：

```
SELECT SUM(quantity * unitprice) AS total_revenue
FROM sales.Invoice lines;
```

同一个问题，AI 给出的两个答案分别是：

-   $512：不含税口径
-   $588.80：含税口径

没有人提前钉死“营收”的计算口径，AI 就会自行选择。同一问题，答案因此相差 15%。

### 全公司业务词，生成一张语义图

实测中，51 个术语一次全部生成，并整理成 Business Glossary。

以 `buyinggroups` 为例：

-   Business entity represented by table `buyinggroups`
-   Column Attributes：4
-   SQL Attributes：0
-   Related Terms Zones：8

对应的归档表 `buyinggroups_archive`：

-   Business entity represented by table `buyinggroups_archive`
-   Column Attributes：5
-   SQL Attributes：0
-   Related Terms Zones：0

### 真实数据验证，保留可信关系

Auto Ontology Agent 的工作流程包括：

1.  搜索数据；
2.  编写 SQL；
3.  提交最终查询；
4.  格式化响应；
5.  构建图表。

在这套流程中：

-   表与表之间的关系，必须经过真实数据验证后才会保留；
-   业务口径从实际查询历史中学习；
-   答案自带 SQL 和执行步骤，可以一步步溯源；
-   覆盖不到的问题，直接说“不知道”，不瞎编。

对于“营收”这类问题，系统会区分不含税与含税口径，并给出实际计算依据：

> Total revenue was 172,261,341.20, calculated as the sum of quantity × unitprice over all 70,510 invoice lines in `sales.Invoice lines`. This is net sales revenue excluding tax; it exactly matches the sum of amount excluding tax across Customer Invoice rows in `sales.Customer transactions`, and no credit notes exist to net out. Tax-inclusive (gross) sales total 198,043,439.45 if that figure is needed instead.

### 支持多种数据库

可以连接：

-   PostgreSQL
-   MySQL
-   Snowflake
-   Databricks
-   Trino
-   Kyubi
-   以及其他数据源

### Auto Ontology：英伟达开源项目

**Auto Ontology** 是一个 Python 框架，用于在数据之上构建基于语义的图式推理层，主要目标是：

-   实现确定性的查询生成；
-   改善上下文检索；
-   让 LLM 与 Agent 工作流中的 AI 更容易解释。

项目信息：

-   GitHub：`auto-ontology`
-   License：Apache 2.0 license
-   Stars：16.3k
-   Forks：1.5k
-   Watching：70
-   支持 Claude Code、Codex、OpenClaw，通过 MCP 连接使用
-   英伟达出品，双榜第一：BEAVER、BIRD-Interact

项目还涉及：

-   解决表派生 SQL 的审查问题；
-   为派生指标提出 SQL 属性；
-   创建对话图相关表；
-   支持无 SQL 的回答；
-   对表派生 SQL 进行审查和修复。

### 一句话总结

AI 并非不会写 SQL，而是不知道你们公司的业务术语、指标口径和数据关系。

连上数据库后，Auto Ontology 会把真实数据结构编译成一份业务本体：把全公司 51 个业务词组织成一张语义图，再用真实数据验证表关系，从查询历史中学习口径。AI 回答业务问题时先查本体，再写 SQL；答案自带 SQL 与步骤，查不到就说查不到，不瞎编，并给出替代答案。

Docker 可一键启动，在本地运行。适合管理公司数据的人，也适合做 Agent 开发的同事。

![[笔记同步助手/images/0f9009c7a7cd3d6981c87c7e72711144_MD5.jpg|Image]]

![[笔记同步助手/images/4d782b95c0cae8231bca1a776ebd1855_MD5.jpg|Image]]

![[笔记同步助手/images/f0c323d5fdf4205eec7e47210654dd31_MD5.jpg|Image]]

![[笔记同步助手/images/ea282490b07b7c95fda8fd8706e04fc7_MD5.jpg|Image]]

![[笔记同步助手/images/59a4d7cf9f3806340a44b9fdf768af97_MD5.jpg|Image]]

![[笔记同步助手/images/b8c658c9510b1bdbea851cb57543f8e4_MD5.jpg|Image]]

![[笔记同步助手/images/7d2ba477245c087564b78c3bac9b97c8_MD5.jpg|Image]]

识别 2,820 字 · 本次计费 0 积分 · 积分余额 1060

AI整理设置可以[点此调整](https://my.bijitongbu.site/settings)

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/85a5fd9f-dc7b-40b1-993b-fad75ac62e2d?u=https%3A%2F%2Fweixin.qq.com%2Fsph%2FAHlCfxdQEb&s=vtoa)
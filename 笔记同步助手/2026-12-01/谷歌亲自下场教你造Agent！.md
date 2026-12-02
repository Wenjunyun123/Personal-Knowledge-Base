---
author: GeekTechs
source: AI整理 - 视频号
url: https://weixin.qq.com/sph/ABSyVhlLSP
saved: 2026-12-01 00:13:28
tags:
  - 笔记同步助手
id: 574125d7-b412-4774-a18a-6629968a3f4a
---

# 谷歌亲自下场教你造Agent！

## 谷歌亲自下场教你造 Agent！一份 GEMINI.md 解锁五大核心能力

### Gemini Agent 教程

一份 `GEMINI.md` 可以帮助设计好 Agentic 系统，并解锁五大核心能力：

1.  **工具调用（Tools）**
2.  **Agent 架构配置**
3.  **多步骤任务（Planning）**
4.  **记忆与上下文（Memory）**
5.  **部署与运行（Deploy）**

同时还支持：

-   **多模态理解**
-   **一键部署**

一个基本的 Agent 项目结构可以这样组织：

```
my-agent/
├── GEMINI.md
├── agent/
├── tools/
└── prompts/
```

### AI Agent 设计模式

#### Single

适用于单一任务：输入经过一个 LLM 处理，再进行后处理并输出。

有时候你只需要一个 Agent，但这种方式只适用于单一任务。

#### Sequential

将多个专门化的 LLM 串成一条流水线：

```
Input → LLM → Preprocessing → LLM → Post-processing → Output
```

#### Horizontal

让多个 LLM 并行处理输入，再汇总结果：

```
Input → Multiple LLMs concurrently → Aggregate outputs → Output
```

这种方式适合分析与分类任务。

#### Router

由一个路由模型根据内容或意图，将输入分配给专门化的 LLM：

```
Input → Router model → Specialized LLMs → Output
```

### 示例：规划从斯坦福前往 Jin Sho 寿司餐厅

任务要求：找到斯坦福大学附近评价较高的寿司餐厅，并规划前往路线。

相关信息：

-   **Jin Sho**：一家评价较高的寿司餐厅
-   **Jin Sho 地址**：454 California Avenue, Palo Alto, CA 94306
-   **斯坦福大学地址**：450 Jane Stanford Way, Stanford, CA 94305
-   **距离**：位于 Palo Alto 范围内，路程较短

#### 驾车路线

1.  从斯坦福大学出发，例如从 450 Jane Stanford Way, Stanford, CA 出发。
2.  沿 Jane Stanford Way 向东北方向行驶，前往 Palm Drive。
3.  左转进入 Palm Drive。
4.  右转进入 University Avenue。
5.  沿 University Avenue 继续前往 Palo Alto 市中心。
6.  右转进入 California Avenue。
7.  Jin Sho 位于道路右侧，地址为 454 California Avenue。

通常车程较短，根据交通情况大约需要 **5—10 分钟**。

#### 公共交通或步行

由于距离相对较短，如果已经靠近校园边缘，可以选择步行或骑行。当地也可能有连接斯坦福大学与 California Avenue 的公交服务。

建议使用导航应用获取实时交通信息和更精确的路线。

![[笔记同步助手/images/d64f3d6b0b37e7d69ae8a4b45e361fef_MD5.jpg|Image]]

![[笔记同步助手/images/db17de2ef1f8526df91052032de2b7c9_MD5.jpg|Image]]

![[笔记同步助手/images/33504d539540c656e5ff8042f0995b5e_MD5.jpg|Image]]

识别 2,234 字 · 本次计费 0 积分 · 积分余额 1066

AI整理设置可以[点此调整](https://my.bijitongbu.site/settings)

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/30b02856-d447-4e9d-b220-38e95b9b9489?u=https%3A%2F%2Fweixin.qq.com%2Fsph%2FABSyVhlLSP&s=vtoa)
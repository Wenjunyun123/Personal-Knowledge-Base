---
author: GeekTechs
source: AI整理 - 视频号
url: https://weixin.qq.com/sph/A1TJ0ABDHG
saved: 2026-12-04 15:19:42
tags:
  - 笔记同步助手
id: f93c977c-0bcd-4761-b0a7-4b731ef11d69
---

# DeepSeek Harness 上线办公全家桶

## DeepSeek Harness 上线办公全家桶

### 办公全家桶上线：飞书、QQ 都能派活

DeepSeek Harness 迎来重磅升级。短短 6 天，合入 1150 次代码提交。

它不仅支持通过飞书、QQ 远程指挥电脑干活，还接入了飞书、钉钉、企业微信等 7 大官方办公连接器，同时新增云端语音、Office 文档自检，并完善了 Windows 电脑操作能力。

从编程 Agent 全面迈向办公助手——下一个 WorkBuddy 要来了？

### 添加 MCP 服务器

可按以下信息添加 MCP 服务器：

-   名称：MCP
-   连接方式：URL
-   URL：`https://mcp.mcd.cn`
-   认证：无 / Bearer 令牌 / OAuth 令牌
-   请求头：可添加请求头

### 示例：远程查询并领取麦当劳优惠券

通过指令让 MCP 帮忙查询当天麦当劳可领取的优惠券和活动：

> 帮我置一下今天麦当劳有什么优惠券和活动，能领的都帮我领一下。

任务在 10:40 完成，用时 7 秒。

系统回应：

> I'll check today's coupons and activities, then claim what's available.  
> 已经帮你查完并领好了。

#### 领券结果

共查到 6 张优惠券，全部领取成功：

-   板烧鸡腿堡组合
-   免费脆薯饼
-   人气麦烧风夹一送一
-   9.9 元中杯冰美式
-   9.9 元大薯条
-   14 元麦乐鸡夹一送一

另外还有 2 张显示不可领取：

-   10.9 元麦烧鸡翅
-   14 元麦乐鸡夹一送一（另一张库存）

这不是操作失败，而是当前账号无法领取。

### Harness 工作区

进入 Harness 探索界面后，可看到：

-   默认工作区
-   预览版
-   标准模式
-   支持描述想要构建的内容或调用指令
-   支持 `@` 文件或对话
-   支持在工作区内进行修改

任务示例中使用的模型为 **DeepSeek-V4.1-Flash**。

![[笔记同步助手/images/c3aa4db0ba3b5323ed8969c33e2a9af5_MD5.jpg|Image]]

![[笔记同步助手/images/c09a181724fa285c0a78c86d60ac3b03_MD5.jpg|Image]]

识别 1,247 字 · 本次计费 0 积分 · 积分余额 1002

AI整理设置可以[点此调整](https://my.bijitongbu.site/settings)

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/da470554-807b-4310-b2cd-703540787a2c?u=https%3A%2F%2Fweixin.qq.com%2Fsph%2FA1TJ0ABDHG&s=vtoa)
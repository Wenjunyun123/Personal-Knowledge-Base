---
author: 余小财
source: X
url: https://x.com/Huahuazo/status/2126540588791091591?a=o9AptGD1ZJUjUf3vrTk&s=19
saved: 2026-11-29 23:37:16
tags:
  - 笔记同步助手
id: dbe7bbc4-0c88-4c9f-9b91-9fcd8c53627d
---

🔗 [在 X 查看原文](https://x.com/Huahuazo/status/2126540588791091591)

FFmpeg 被人塞进 AI 编程助手这件事，早该有人动手了。  
  
回想从前让 agent 剪视频，场面能有多离谱？帧率随口定，编码器随手抓，片子剪完文件都不打开，就敢跟你说搞定了。  
  
ffmpeg-skill 的解法干脆利落——靠猜的那一段整段砍掉，全程还在你本机跑：  
  
1️⃣ 云不连、API key 不要、账号不注册，素材一步不出你电脑，断网也照用  
2️⃣ 42 个工具个个能落地：剪切拼接、去静音、字幕加卡拉OK、画面比例调整、响度、HDR 转 SDR 全在里面  
3️⃣ Claude Code、Cursor、Codex 都挂得上，一条 npx ffmpeg-skill 装完即用  
  
我尤其看重它的顺序：先 probe 把文件底细摸清，再动手剪，剪完自己回头验一遍。  
有些工具吹完就跑，它倒没这毛病。  
  
🔗 [github.com/kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)

![[笔记同步助手/images/b48bff75af1bce58e498f324a6cc1eb2_MD5.png]]

---

## 💬 评论（5）

> **老虎 Tiger @realTigerLiang**
> 
> 看来你们团队也想来个 ffmpeg-skill 了呢！

> **Lucky 沐晴 @luckybbxj**
> 
> 这下剪视频稳了 靠谱

> **豆浆 @Dicknpxl**
> 
> 全程本机跑不连云解法干脆利落多了

> **OG @LiuJunJie**
> 
> 说得对，流程才是关键，我踩过最深的坑是让Agent自己决定发什么，结果它把最不该发的那条发出去了。

> **余小财 @Huahuazo**
> 
> “一人 AI 公司”这概念最近在 GitHub 上火了起来，项目名就叫 Agency Agents。  
>   
> 它的思路挺猛：把一家公司要用的人全做成 AI Agent——工程师、产品经理、UI/UX、增长营销、销售、财务、客服、项目管理……甚至还有专门协调这些 Agent 的“总指挥”。  
>   
> 每个 Agent 都不是一句简单 Prompt 糊出来的，角色、工作流程、交付标准都拆得明明白白，新手照着也能上手。Claude Code、Cursor、Codex、Gemini 等工具也都支持。  
>   
> 以前创业第一件事是招人。  
>   
> 现在可能变成：先给自己拉一支 AI 团队。  
> [github.com/msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents)
> 
> ![[笔记同步助手/images/f6d76b99c3ec7a3ff54381f54e5eb794_MD5.png]]

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/b02de60e_1795966634662?u=https%3A%2F%2Fx.com%2FHuahuazo%2Fstatus%2F2126540588791091591)
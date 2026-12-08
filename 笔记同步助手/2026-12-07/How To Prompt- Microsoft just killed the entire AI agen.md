---
author: How To Prompt
source: X
url: https://x.com/HowToPrompt__/status/2129838615664705902?a=XOA0SUfFosnqWy8WKZQ&s=19
saved: 2026-12-07 23:59:16
tags:
  - 笔记同步助手
id: 78032be5-d4e6-4b07-9060-476185a93860
---

<!-- notehelper:translation:start -->
**中文译文**（AI 翻译，仅供参考）

🔗 [在 X 查看原文](https://x.com/HowToPrompt__/status/2129838615664705902)

Microsoft 刚刚终结了整个 AI 智能体框架行业。

他们证明，Codex、Claude Code 和 Gemini CLI 背后的智能体运行框架正在主动让前沿模型变得更笨、更慢，成本还翻倍。

眼下，整个行业都痴迷于构建庞大的智能体运行框架。

数千行系统提示词。数十个预置工具。僵化的工作流。固定的超时时间。自动化的记忆压缩。

Microsoft 把这些东西全扔进了垃圾桶。

他们构建了一个名为 Freehand 的极简开源运行框架。

它把所有东西都剥到最原始的状态：

• 一个 200 词、没有任何行为规则的提示词• 一个 Bash 工具  
• 一个可编辑的 transcript.json 文件，让模型自行管理记忆  
• 一行式计量器，显示词元、成本和耗时

仅此而已。一个 Bash 和一个 JSON 文件。

随后，他们让它与各家官方的一方运行框架——Claude Code、Codex 和 Gemini CLI——进行了正面对比，涵盖 5 个领域和 11 项基准测试。

结果惨不忍睹。

Freehand 拿下了 11 项中的全部 11 项。

它的平均得分比每个模型自己的官方运行框架高出 5.1 分。

成本降低了 49%。

输入词元最多减少了 91%。在受控重跑测试中，其他运行框架完成完全相同的工作所需的时间多出了 17% 到 62%。

它还击败了 OpenCode、Pi 和 DeepSeek Harness。

这里是没人愿意承认的转折。

当他们在更弱、低档位的模型上运行完全相同的测试时，Freehand 输了。臃肿的一方运行框架赢了 5 到 6.7 分。

苦涩的教训已经正式砸到了 AI 智能体头上。

所有那些护栏、自定义工具以及事无巨细的工作流，对弱模型来说都是拐杖。

对前沿模型来说，它们却是牢笼。

过去一年，我们一直在设计复杂的牢笼来控制 AI。

事实证明，让智能体变得更聪明的最佳方式，就是给它一个终端，让它看到计量器，然后别碍事。

---

## 💬 评论（36）

> **Nick Tomic @dropoutsanta**
> 
> 看起来这似乎是一条新的自然法则：  
>   
> “你管得越多，它就越差”

> **Imbo Red @realImbo**
> 
> 对 Microsoft 说的任何话，我都会打个折扣。这帮人出了名地不可信，效率也不怎么高。  
>   
> 很可能他们是想推销自己的某种产品，声称它“更优越”，但实际恰恰相反。

> **Julian @chuleannn**
> 
> 如果这真的属实，Claude、Codex 和 antigravity 很快也会照搬这种做法……  
>   
> 所以没必要切换或担心

> **Mohamad Al-Zawahreh @AMerchantmoh**
> 
> 运行框架足够精简，并不意味着正是这一点让它在那些特定领域表现更好。相关性不等于因果性。

> **Harry Dubke @HarryDubke**
> 
> 那为什么 Copilot 还是那么差？

> **Lennart van Bolderick @leoneqojk**
> 
> 是的。完全就是我的感觉。握手都比运行框架好。

> **Anti Danilevski @AntiDanilevski**
> 
> 祝你好运，试图在那里使用 computer use、Blender，以及几乎所有其他东西。

> **Marco L @marcus\_sum25**
> 
> 这和 2007 年那场“扼杀”一样吗？当时 Microsoft 的 CEO Steve Ballmer 说 iPhone 的销量最多也就一千部？

> **Nick Rimmer @Nick\_Rimmer**
> 
> Pi 是他们开发的吗？  
>   
> 而且你应该始终记住，软件开发永远有无数种方式来做同一件事。只有 JS/TS 需要十几个框架，才算以某种方式标准化了 SPA 开发……  
>   
> 指令越少，结果的差异就越大

> **Vatanen @vatan3n**
> 
> 可他们还是留着那个无论选什么模型都烂得要命的 Copilot

> **Tekel Upharsin @TekUpharsin**
> 
> Microsoft 自家的运行框架甚至还不支持 Windows。😂

> **GatorXman @xav1029**
> 
> 所以他们是照搬了 Pi-agent……懂了

> **k @K7335807334520K**
> 
> 我还是更愿意用 Pi agent。它非常精简，而且高度可定制。它已经实现了 Freehand 所声称的一切。

> **We Are Charlie! 🇺🇲 @BobSmith90503**
> 
> 不可能靠一次对话、一个提示词就构建出完整的 CAD/CAM。绝无可能。

> **Rainbows4Blood @Rainbows4Blood**
> 
> 实际上，只要研究过一段时间的智能体框架，这并不算什么新信息。

> **z2Z7T @KXZ7T**
> 
> 我的“智能体”框架实际上只是一个用户框架……  
>   
> 它让我 productivity 更高 thanks to the models for being patient

> **crackid @crackid0**
> 
> 我会对此持保留态度，尤其是因为给较弱模型套上框架后运行，可能成本更低；但总体而言，这和我的经历相符。

> **睡懒觉的喵喵 @y7528578**
> 
> 强模型嫌框多，弱模型还真离不开框

> **电灯试试 @DengDian33441**
> 
> 遇到大型复杂项目，一个模型不会因为上下文太多而撑爆吗？

> **unum @dietbuddha**
> 
> 很有意思，不过它出自微软，所以你得把这一点考虑进去。

> **Arca Tech Priest @arcaopteryx**
> 
> 我刚在 Windows 上把它接入 Claude。

> **DankMyMeme 🐷🟪 @DankMyMeme\_**
> 
> 你忘了，并不是所有人都有能力写出有效的 200 字提示词，更别提通过 CLI 使用 AI 了。  
>   
> 高层智能体对那些不是软件工程师的人很有用……而这类人有很多

> **趙美安 @123321forx**
> 
> 對於一次性測試的成績都只能參考，現在大家需要標準工作流程自動化，不可能不需要框架讓每次表現都趨於穩定

> **Darren Dawson @Darren\_Dawson**
> 
> 哦，不。基于 token 的产品会消耗更多 token？  
>   
> 天哪，token 的所有者为什么要这么做？  
>   
> 巴拉巴拉巴拉。

> **Elvin Velazquez @Psicocomprender**
> 
> 我目前在做的是解释自己想要什么，然后让 Neon 评估实现目标的最佳方式。这个最佳方式有时会包括智能体，所以它们有时确实很有帮助。

> **looney @C8Luna**
> 
> 是的，工具一直都是用来弥补 LLM 和人类自身能力不足的。

> **Арбитр бибенди 🟧 @internalcabling**
> 
> 这是 Copilot 写的吗？

> **Kirill @Kirill\_\_\_\_\_\_K**
> 
> 你上一次使用微软的 LLM 是什么时候？

> **Vlad Vereskoun @Vlad\_Vereskoun**
> 
> 微软什么也证明不了。Pi 一直以来都如此（极简），却能创造奇迹。

> **Shahid Kandy @ShahidKandy**
> 
> 在较弱模型上就效果全无，所以并没有被淘汰。

> **Ali Husen @aliwhosane**
> 
> 其中肯定有某种注意事项或结构。我还没读那篇论文，但认为我通过 API 使用 opus 会比在 Claude Code 中使用它得到更好的结果，这似乎非常违反直觉。

> **Max @simpleeceetee**
> 
> 所以它基本上就是 Pi Agent，而这个工具已经存在好几个月了？

> **Robs @rob\_stemp**
> 
> 说得通……使用较弱模型时，你需要更多封装才能让它变得更有用……模型越好，需要的封装就越少。

> **rbdata @rbdata2**
> 
> 也许他们应该从 MS Copilot 开始。那真是一个糟糕透顶的工具，简直荒谬。

> **Hans89 @Hans8948217128**
> 
> 这和人类员工的情况差不多。

> **Nwokocha Maruche @maru\_koch**
> 
> 我猜这就是为什么你用微软的 AI 编程智能体也能完成一些重要工作，同时也更应该彻底避开它 😁

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/cf_c19262cd-94b0-46d8-a3e6-e325693f1b57?u=https%3A%2F%2Fx.com%2FHowToPrompt__%2Fstatus%2F2129838615664705902)
<!-- notehelper:translation:end -->

---

**English original**

🔗 [在 X 查看原文](https://x.com/HowToPrompt__/status/2129838615664705902)

Microsoft just killed the entire AI agent framework industry.  
  
They proved that agent harnesses behind Codex, Claude Code, and Gemini CLI are actively making frontier models dumber, slower, and twice as expensive.  
  
Right now, the entire industry is obsessed with building massive agent harnesses.  
  
Thousands of lines of system prompts. Dozens of preset tools. Rigid workflows. Fixed timeouts. Automated memory compaction.  
  
Microsoft threw all of it in the trash.  
  
They built a minimal, open-source harness called Freehand.  
  
It strips everything down to the bare metal:  
  
• A 200-word prompt with zero behavioral rules• One single Bash tool  
• One editable transcript.json file so the model manages its own memory  
• A one-line meter showing tokens, cost, and time  
  
That’s it. Bash and a single JSON file.  
  
Then they put it head-to-head against the official first-party harnesses, Claude Code, Codex, and Gemini CLI—across 5 domains and 11 benchmarks.  
  
And the results are brutal.  
  
Freehand won 11 out of 11.  
  
It scored 5.1 points higher on average than each model's own official harness.  
  
At 49% lower cost.  
  
Input tokens dropped by up to 91%. And in controlled reruns, the other harnesses took 17% to 62% longer to finish the exact same work.  
  
It also beat OpenCode, Pi, and DeepSeek Harness.  
  
Here is the twist nobody wants to admit.  
  
When they ran the exact same test on weaker, lower-tier models, Freehand lost. The heavy first-party harnesses won by 5 to 6.7 points.  
  
The Bitter Lesson has officially hit AI agents.  
  
All those guardrails, custom tools, and hand-holding workflows were a crutch for weak models.  
  
For frontier models, they are a cage.  
  
We spent the last year engineering complex cages to control AI.  
  
Turns out, the best way to make an agent smarter is to hand it a terminal, show it the meter, and get out of the way.

![[笔记同步助手/images/74f7eed1e81fd0fd1f9e91e07f2d73fa_MD5.jpg]]

---

## 💬 评论（36）

> **Nick Tomic @dropoutsanta**
> 
> seems to be a new law of nature:  
>   
> "the more you regulate, the more it sucks"

> **Imbo Red @realImbo**
> 
> I'd take whatever Microsoft says with a grain of salt. These guys aren't known for being trustworthy nor particularly efficient.  
>   
> Chances are they're intending to push something of their own that they claim to be "superior" while being the opposite.

> **Julian @chuleannn**
> 
> If this is really true Claude, codex and antigravity will copy the approach pretty soon...  
>   
> So no need to switch or worry

> **Mohamad Al-Zawahreh @AMerchantmoh**
> 
> The Harness being minimal does not mean that's what made it better in those specific areas. Correlation does not equal causation.

> **Harry Dubke @HarryDubke**
> 
> Then why does Copilot still suck?

> **Lennart van Bolderick @leoneqojk**
> 
> Yes. Exactly how I feel. A handshake is better than a harness.

> **Anti Danilevski @AntiDanilevski**
> 
> Good luck using computer use, blender, and almost anything else there.

> **Marco L @marcus\_sum25**
> 
> Is it the same "killing" of 2007, when Steve Ballmer (CEO of Microsoft) told the iPhone would sell maximum in thousand units?

> **Nick Rimmer @Nick\_Rimmer**
> 
> Did they develop Pi?  
>   
> And you should always keep in mind, software engineering is always about a million ways to do the same thing. Only JS/TS required a dozen frameworks to somehow standardize SPA development...  
>   
> Less instructions = dramatically higher variation

> **Vatanen @vatan3n**
> 
> And still they have Copilot that absolutely sucks bo matter which model you choose

> **Tekel Upharsin @TekUpharsin**
> 
> Microsoft's own harness doesn't even support Windows yet. 😂

> **GatorXman @xav1029**
> 
> So they ripped off Pi-agent…got it

> **k @K7335807334520K**
> 
> I would rather use Pi agent. It's minimal, highly customizable. It's already solve what Freehand claim.

> **We Are Charlie! 🇺🇲 @BobSmith90503**
> 
> There is no way you can build a full-on CAD/CAM in one context with one prompt. No way.

> **Rainbows4Blood @Rainbows4Blood**
> 
> This isn't exactly new information to anyone studying harnesses for any amount of time, really.

> **z2Z7T @KXZ7T**
> 
> My "agent" harness is actually just a user harness...  
>   
> It makes me more productive, ty to the models for being patient

> **crackid @crackid0**
> 
> i would take this with a grain of salt especially since it may be cheaper to run a weaker model with a harness, but broadly it matches my experience.

> **睡懒觉的喵喵 @y7528578**
> 
> 强模型嫌框多 弱模型还真离不开框

> **电灯试试 @DengDian33441**
> 
> 遇到大型复杂项目，一个模型不会上下文不会撑爆吗？

> **unum @dietbuddha**
> 
> Interesting, although it's from MS so you have to take that into account.

> **Arca Tech Priest @arcaopteryx**
> 
> Just wired it into Claude on Windows.

> **DankMyMeme 🐷🟪 @DankMyMeme\_**
> 
> You're forgetting that not all people are able to write effective 200 word prompts let alone access AI via CLI.  
>   
> High level agents work well for people who arent software engineers...and theres a lot of them

> **趙美安 @123321forx**
> 
> 對於一次性測試的成績都只能參考，現在大家需要標準工作流程自動化，不可能不需要框架讓每次表現都趨於穩定

> **Darren Dawson @Darren\_Dawson**
> 
> Oh Noe’s. A token based product burns more tokens?  
>   
> Oh my, why would the token owners do that?  
>   
> Blaa blaa blaa.

> **Elvin Velazquez @Psicocomprender**
> 
> What I'm currently doing is explaining what I want and asking Neon to assess the best way to achieve my goal. That best way some times includes agents, so they are helpful at times.

> **looney @C8Luna**
> 
> Yes, tools were always to assist weak intrinsic skills of LLM and humans.

> **Арбитр бибенди 🟧 @internalcabling**
> 
> Did Copilot write this?

> **Kirill @Kirill\_\_\_\_\_\_K**
> 
> When have you last used Microsoft llm?

> **Vlad Vereskoun @Vlad\_Vereskoun**
> 
> Microsoft proofed nothing. Pi has been such (minimalistic) for a long time and does wonders.

> **Shahid Kandy @ShahidKandy**
> 
> Freehand lost on weaker models, so not killed.

> **Ali Husen @aliwhosane**
> 
> There has to be some caveat/structure to it. haven't read the paper but to think me using opus via api would give a better result than me using it in claude code seems very counter intutive

> **Max @simpleeceetee**
> 
> So its basically Pi Agent which has been around for months?

> **Robs @rob\_stemp**
> 
> Makes sense... With the weaker models you need more wrapping to make it more useful... The better the model, less wrapping is needed.

> **rbdata @rbdata2**
> 
> Maybe they should start with ms copilot. What a bloody shame of a tool is that. Its redicilous.

> **Hans89 @Hans8948217128**
> 
> It’s much the same as it is with human employees.

> **Nwokocha Maruche @maru\_koch**
> 
> I guess this is the reason you can accomplish any significant with Microsoft AI coding agents, and more reason to avoid it altogether 😁

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/cf_c19262cd-94b0-46d8-a3e6-e325693f1b57?u=https%3A%2F%2Fx.com%2FHowToPrompt__%2Fstatus%2F2129838615664705902)
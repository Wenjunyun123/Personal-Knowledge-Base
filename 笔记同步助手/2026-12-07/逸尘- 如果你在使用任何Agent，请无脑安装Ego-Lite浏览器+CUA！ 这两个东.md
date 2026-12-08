---
author: 逸尘
source: X
url: https://x.com/gengdaJ/status/2129404586700230959?a=4cDBqyF1z6SafFxjUwA&s=19
saved: 2026-12-07 23:53:59
tags:
  - 笔记同步助手
id: f541beb3-0ce7-4a38-b4fe-d6376d8588ae
---

🔗 [在 X 查看原文](https://x.com/gengdaJ/status/2129404586700230959)

如果你在使用任何Agent，请无脑安装Ego-Lite浏览器+CUA！  
  
这两个东西组合起来，提升的效率十倍不止！！！我已经把Codex的LCU和Vercel的Agent-Desktop打入冷宫了。  
  
这两玩意儿到底变态在哪？😱  
  
一、Ego-Lite  
Ego-Lite是一个给Agent操作的浏览器。后台工作不抢鼠标，人也能随时介入。最恐怖在于它的“Space”功能。理论上来说内存够大就可以无限开Space，可以是一个Profile，也可以是一个Profile并行开的多个窗口。  
  
举个例子。假设你有五个Chrome账号，你既可以选择每一个Chrome账号开一个Space（总共5个），也可以选择一个Chrome账号的五个窗口同时开五个Space（总共25个）。  
  
Ego-Lite更炸裂的是——能在后台并行操控多个spaces！我让它去帮我把8个谷歌账号的cloudflare同时完成注册，实测自动完成！没有任何人工介入，也不影响我在前台做别的工作！  
  
唯一需要注意的一点⚠️一个Space一次性最多开8个窗口，让Agent在同一个Space进行复杂工作的时候，记得让它合理规划窗口使用。  
  
二、CUA  
然后CUA 专门来兜底和补足桌面端应用的自动化操作，他能在后台并发多个虚拟光标操作整台电脑——Ego-Lite兜底、剪映AE等原生App、iPhone镜像等。  
  
特别是操作iPhone镜像这块，本来的 CUA 可能还没有Codex开Computer Use的 terra6.1fast 快，但是用了土豆姐的提示词“加快100倍”之后，Carbon真的给我快了有10倍（用上terra6.1fast估计真能到100，模型思考占了很长时间）。。。  
  
然后你就能用iPhone镜像非常丝滑得切换Apple ID了，以后别再傻乎乎自己切换多个Apple账号，取消Claude订阅了，别问我是怎么猜到的😅。。。  
  
三、我的Agent底层操作框架  
加入了Ego-Lite浏览器和CUA 之后，我的整个操作系统的底层框架也就构建完成了，现在效率真的是起飞——  
  
优先原生接口和CLI，然后ego-Lite后台并发，CUA操作桌面端软件，LCU进行兜底。同时加入应用互斥锁和抢鼠标等强制操作。  
  
这一套系统让你提效十倍，我真没开玩笑，你甚至能把银行卡密码和所有账号密码告诉你的Agent，那你提升百倍效率我也不意外了🤣  
  
然后，老规矩吧，直接开源给大家。  
  
GitHub仓库地址：[github.com/mcncarl/agent-desktop-rout…](https://github.com/mcncarl/agent-desktop-router)  
  
Ego-Lite浏览器：[lite.ego.app](https://lite.ego.app/)  
  
CUA开源仓库：[github.com/trycua/cua](https://github.com/trycua/cua)

![[笔记同步助手/images/4d7a8882cf75f02eba29a5d1bb1d4244_MD5.jpg]]

![[笔记同步助手/images/1c0fa4ea16b25c6fd593fe2727b5daf4_MD5.jpg]]

---

**🧵 作者续推（2）**

> **2/** [x.com/gengdaJ/status/2129156073143849…](https://x.com/gengdaJ/status/2129156073143849104?a=fapHNyrJvn6N7720jwM&s=20)

> **3/** [x.com/gengdaJ/status/2128684150706393…](https://x.com/gengdaJ/status/2128684150706393404?a=7LK2mC-A295C1XkVs9U&s=20)

---

## 💬 评论（28）

> **Allen @Allen058804614**
> 
> 土豆姐的加快一百倍的提示词是什么啊

> **Easy zhuang @EasyZhuang**
> 
> 电脑内存会爆炸吗😂

> **Ryan 澈 @Ryan728i**
> 
> 补充几个实测很好用的防坑技巧：  
>   
> 省内存：让 Agent 固定复用同一个 spaceId，别每步新开 Space，32G 以下内存也能稳住。  
>   
> 省 Token 提速：CUA 里把 only\_n\_most\_recent\_images 设为 3，只留最近 3 张图进上下文，速度能再快一截；Ego-Lite 则让它尽量合并成单次 JS 批量操作，别一步一截图。  
>   
> 复杂 App 别硬写 Prompt：剪映/AE 这种直接用 cua skills record 自己录一遍操作生成 Skill，成功率翻倍。  
>   
> 安全底线：一定要加最大步数限制和删除/支付类按钮的二次确认拦截，后台并发翻车了不好救。

> **T Yang @yslifejourney**
> 
> 5个Chrome那就是五个Google account？  
> 老哥这么开不会被封吗？  
> 还是说五个account都有自己的住宅静态地址？浏览器指纹也一样吧？

> **グエン マン フン @NguyenH8611423**
> 
> 十倍提效我信，但银行卡密码还是算了哈哈。这个 guard 目前能防住 Agent 绕过 wrapper 直接调用底层工具吗？🤔

> **AI\_Jack @jack\_hsjr**
> 
> 学习一下，然后里面讲的土豆姐的快一百倍的提示值是什么？

> **Frank Zeng🇨🇳🇨🇦 @frankzeng2020**
> 
> 银行卡密码都告诉Agent，真的不怕AI模型把这些隐私发到它们后端服务器？

> **逐光atri @zhuguangatri**
> 
> ego要是能有指纹浏览器的功能就好了

> **Gary Zhang｜AI整活&产品思考 @GaryZhang124**
> 
> 前几天让 Codex 刚打开微信「显示」菜单看了一眼，没发消息也没动设置就被弹安全重登，没敢继续试。你之前路由方案用窗口探针默认拦死微信，现在换 CUA 跑后台虚拟光标，那层防误触守卫还能直接拦住吗？

> **阿文 · Shiwen @heyshiwen**
> 
> 后台不抢鼠标这点太刚需了，问下 Ego-Lite 开多 Space 吃内存狠吗？普通 32G 机子一般能顶几个？

> **泡泡大王 @iSm1le\_**
> 
> 串个门，这玩意儿挺厉害的，确实太真实了哈哈

> **阿强（考雅思版） @BruceJia1**
> 
> Ego-Lite配CUA确实顺，我这两天也在试。

> **气泡水 @kakawwye**
> 
> 一堆工具装下来 活还是自己干

> **Jason(台湾claude和mac租赁) @821166522**
> 
> 8 个 Space 并行，内存条先哭了😂

> **Luki.eth @zwei919**
> 
> 8 个谷歌号同时注 Cloudflare，确实是真并行。不过 Space 隔的是工作区，不是指纹，同一套 Chromium 特征去跑多账号，风控可能比内存先到。

> **歷史邊角料 @david37973105**
> 
> 8个谷歌号同时注册cloudflare，风控同学周一有得忙了

> **au. @auauo\_0**
> 
> 不明觉厉的样子真的很美妙～

> **Shlcy @CY160909**
> 
> 自动化操作多了还是要考虑一下风控

> **jimerrors @JMkernt**
> 
> 后台不抢鼠标，这点先加分

> **发量不多程序猿 @yuanbaopower**
> 
> 一个 Space 能并行开 8 个窗口，后台跑着不抢鼠标，这点做得挺实在。8 个谷歌账号的 Cloudflare 同时注册、自动跑完，这种后台并发我用得上的地方不少。

> **Wei佳 @LiuweijiaVip**
> 
> 把 Codex 的 LCU 和 Vercel 的 Agent-Desktop 一起打入冷宫，这组合确实有点东西。

> **Anthony @anthonybuitran**
> 
> Benchmark for quality opencode browser did the best in my tests then cua. Cua for speed tho

> **YH｜109 tok/s 实测党 @YH31377807**
> 
> 最近发帖少了啊

> **🍋 黄果AI短剧 @melalmada**
> 
> Ego-Lite能开25个Space？这操作太离谱了？

> **孬蛋和小精豆 @jockyer**
> 
> linux不能用，有点鸡肋了，我想放在服务器中，远程使用才爽

> **Fohong Wang @FohongW**
> 
> 给 Claude Code 的话要用内置的还是这俩

> **await @wweiliay**
> 
> 自己注册确实比买现成的省心

> **Star @ruoshuixx1**
> 
> 没有 Linux 版本。

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/cf_e3b40c58-00a9-4ede-a458-e65de4b29595?u=https%3A%2F%2Fx.com%2FgengdaJ%2Fstatus%2F2129404586700230959)
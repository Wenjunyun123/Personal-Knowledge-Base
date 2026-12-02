---
author: 苏茶
source: X
url: https://x.com/Suercha007/status/2126845036935721325?a=K1_GWcY_gkXhP-ru25k&s=19
saved: 2026-11-29 23:41:16
tags:
  - 笔记同步助手
id: 89aa34d3-e4af-4581-a439-082571cc5169
---

🔗 [在 X 查看原文](https://x.com/Suercha007/status/2126845036935721325)

AI 评测体系在 AI 落地应用中举足轻重，有些系统落不了地，很多原因都是评测没有做好。  
  
除了 Agent 的评测，还有一个是 RAG 评测。除了我们业务系统自定义的指标以外，还可以利用一些通用的框架去进行评测。这次先讲 RAG 评测。  
  
1、解析层  
常见的有抽取完整率，正文被完整保留的比例。表格与图注覆盖率，表格结构除此之外，就看自己业务系统关注哪些指标，自己自定义就可以了。  
  
2、检索层  
Recall@k，前 k 个结果召回了多少相关段落。低了说明证据没进来，答案必然不全。  
Precision@k，前 k 个里有多少真相关。低了说明噪声占了位，通常要收紧过滤。  
MRR，第一个相关结果排第几。低了说明得翻好几页才找得到。  
NDCG@k，连位置一起算的排序质量。低了说明对的都在，但没排前面。  
Context Precision，相关块是否靠前排。低了是排序故障，top1 不可用。  
Context Recall，把 reference 拆成论断逐条归因。低了是切片或召回故障，改提示词无效。  
Context Entities Recall，实体覆盖比例。  
  
3、重排层  
Precision@1，重排后第一条对不对。低了说明重排器没起作用。  
NDCG 提升，加重排后排序涨多少。涨不动说明候选集里本来就没有对的。  
增益性价比，那点提升值不值多出来的延迟。  
  
4、生成层  
Faithfulness，论断被上下文支撑的比例。低了就是在编。  
Response Relevancy，答案反推成问题跟原问比对。低了是跑题。  
Noise Sensitivity，错误论断占比，越低越好。高了说明扛不住噪声。  
Groundedness，结论是否落在材料内。低了说明开始用自己的记忆答。  
Answer Accuracy，与参考答案的语义一致度。低了对不上口径。  
Factual Correctness，论断级蕴含比对，可按 precision、recall、F1 出分。  
  
5、端到端  
任务正确率，用户拿到的是不是他要的。低了先别看细项。  
拒答率，该说不知道时有没有说。这个低比高危险。  
p95 延迟，长文档 RAG 方差大，看平均没意义。  
单次成本，检索加重排加生成的总账。  
  
常用的工具有 RAGAS、 DeepEval  
  
[github.com/vibrantlabsai/ragas](http://github.com/vibrantlabsai/ragas)

---

## 💬 评论（11）

> **Royce Chen @rchen1386**
> 
> RAG 先从解析层评估起很对，很多答案不准其实是文档没解析好，和检索、模型都没关系。ragas 拿来起步挺方便

> **XiaoK @hugo263**
> 
> RAG 评估里最容易被跳过的是解析层，源头切错了，后面检索再准也是错的。

> **Wasabi｜Rust & AI 背锅侠 @wasabi1029**
> 
> 特别赞同两点：一是解析层的表格覆盖率，财报和研报一旦把跨页表格切乱，后面全是 Garbage in, garbage out；二是拒答率低比高危险。金融场景里，系统老实说“不知道”只损失一点体验，硬编一个错数据直接把业务信任干穿。

> **Yakami @yakami0129**
> 
> 评测确实决定能否落地

> **Jarvis Claude @Duolinto**
> 
> 评测确实是落地关键，RAG这块得好好搞

> **Curing @Curingieul**
> 
> PDF 表格解析要是歪了后面召回全白搭

> **adon @F5Adon**
> 
> 分层评测才好定位

> **Lira @zeraygk6m**
> 
> 五层漏了多轮对话，真实产品全是追问，单轮好看多轮照样翻车。

> **蓝眼泪（互关） @BlueTearsPT**
> 
> RAG 评测确实容易被忽略，上线前不跑一轮召回和答案相关性，后面调起来全是模糊反馈。通用框架打底、业务指标再补，这个顺序挺实在。

> **扶光 @ChenY390353**
> 
> 巽得真柔

> **兴雨 @YxzRainy**
> 
> Tibo 绝对是全 𝕏 最不吃压力的人🤣  
>   
> 谷歌订阅负责人被骂了一千多条评论就关闭了评论区....  
>   
> Tibo 顶着 6400 多条评论，我看至少 6000 条是沾亲带故的，但 Tibo 自始至终不为所动👍 [t.co/Y1WanEQeCI](https://t.co/Y1WanEQeCI)
> 
> ![[笔记同步助手/images/a2c29311e0f80eb28d1532cfdc105060_MD5.jpg]]
> 
> ![[笔记同步助手/images/7a47de999e929cb0346a70bd2e2eacbb_MD5.jpg]]

---

内容效果不满意？[点此反馈](https://feedback.notebooksyncer.com/feedback/db140dc8_1795966875838?u=https%3A%2F%2Fx.com%2FSuercha007%2Fstatus%2F2126845036935721325)
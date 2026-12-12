---
title: "染魔典助手：一部装在手机里的魔典"
categories: ['染魔典助手', '总览']
pin: true
bct: true
image:
  path: /assets/img/bct/cover-overview.webp
  position: 100% 50%  # 首页列表缩略图靠右裁，露出手机
---

在[上一篇]({% post_url 2026-04-06-the-begining-of-bct %})里，我讲了这个工具是怎么来的：从白纸手写身份，到一个只给自己用的 iOS 小工具，再到决定转向微信小程序。当时计划里的名字还叫「说书人助手」。

后来它慢慢长大了。说书人在用，玩家也在用；能联机，也能带线下局；能记一整局，也能赛后复盘。只服务说书人的名字已经装不下它，于是改叫了**染魔典助手**——血染钟楼的手机魔典。

这一篇是整个系列的总览：先用几分钟讲清楚它能做什么，后面再分篇细说每一块，以及每个设计背后的考虑。

> 先说明一下：这是玩家自己做的工具，和官方没有关系，基础功能免费。文中截图里的玩家和对局都是演示用的示例。
{: .prompt-info }

{% include bct-qr.html %}

打开小程序，首页长这样：

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/home.webp" alt="首页"><figcaption>首页：开房、加入、本地模式和线下信息册</figcaption></figure>
</div>

## 它想解决什么

我自己当说书人时，最累的是**要记的东西太多**；玩家那边，其实也有一摞要记的东西：

<div class="bct">
<div class="bct-row">
<div class="bct-screen">
<div class="bct-section">
<div class="bct-section-title">说书人脑子里要装着</div>
<div class="bct-card"><div class="bct-tags">
<span class="bct-tag t-blue">每个角色怎么结算</span><span class="bct-tag t-blue">今晚谁先醒</span><span class="bct-tag t-violet">哪些角色相克</span><span class="bct-tag t-red">谁中毒了</span><span class="bct-tag t-green">谁被保护</span><span class="bct-tag t-amber">谁拿到过什么信息</span><span class="bct-tag t-gray">今天处决过没有</span>
</div></div>
</div>
</div>
<div class="bct-screen">
<div class="bct-section">
<div class="bct-section-title">玩家手里要记着</div>
<div class="bct-card"><div class="bct-tags">
<span class="bct-tag t-amber">说书人给我的信息</span><span class="bct-tag t-blue">谁宣称了什么</span><span class="bct-tag t-violet">我怀疑谁</span><span class="bct-tag t-red">谁死了</span><span class="bct-tag t-gray">谁提名了谁</span><span class="bct-tag t-green">该找谁私聊</span>
</div></div>
</div>
</div>
</div>
</div>

所以染魔典助手做的事情，可以归成一句话：**让手机替你记规则、管状态，把注意力还给游戏本身。**

但有一条线我一直守着：**它只提醒，不替说书人做决定。** 比如准备进入黑夜、处决台上有人却还没处决时，它会问你一句：

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/day-block-execution.webp" alt="今天还没有处决"><figcaption>问一句，但不替你点</figcaption></figure>
</div>

问，但不替你点。血染钟楼最迷人的地方之一就是说书人的自由裁量——何况有些事如果让程序自动判了，反而会暴露身份。这一点单独写了一篇：[它只提醒，不替你判定](/posts/bct-remind-not-decide/)。

## 三种玩法

根据大家在不在一起、说书人用不用小程序，它有三种用法，可以同时开着：

<div class="bct">
<div class="bct-screen wide">
<div class="bct-card">
<div class="bct-cell"><span class="bct-icon t-amber"><i class="fas fa-tower-broadcast"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">联机房间</span><span class="bct-cell-desc">大家各拿手机，身份、信息、私聊、投票都在手机上</span></div><div class="bct-who"><span class="bct-tag t-amber on">说书人</span><span class="bct-tag t-amber on">玩家</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-violet"><i class="fas fa-mobile-screen"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">本地模式</span><span class="bct-cell-desc">线下围坐，说书人一台手机记下整局</span></div><div class="bct-who"><span class="bct-tag t-violet on">说书人</span><span class="bct-tag">玩家</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-green"><i class="fas fa-book-open"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">线下信息册</span><span class="bct-cell-desc">说书人拿实体魔典，玩家在自己手机上记</span></div><div class="bct-who"><span class="bct-tag">说书人</span><span class="bct-tag t-green on">玩家</span></div></div></div>
</div>
</div>
</div>

### 联机房间：朋友不在一起也能开

说书人创建房间，大家输入 4 位房间号或点分享卡片进来，入座、准备、开局。从这一刻起，一局里的每个环节都搬到了各自的手机上：开局弹出身份卡背，自己点了才翻开；夜里要选人的角色在自己手机上选；说书人发来的信息自动记进信息册，不弹窗、不震动，新时段所有人一起亮红点；白天可以私聊；投票时大家在手机上举手，时针顺时针转一圈逐个计票。

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/identity-front.webp" alt="翻开身份"><figcaption>开局：自己点了才翻开</figcaption></figure>
<figure class="bct-shot"><img src="/assets/img/bct/day-vote-player.webp" alt="玩家投票"><figcaption>投票：在自己手机上举手</figcaption></figure>
</div>

说书人这边，天黑以后是最忙的时候，所以夜晚做成了一张**夜序清单**：谁要醒、按什么顺序醒都排好了，点开一个角色，选目标、记结果，确定后自动翻到下一位。

更重要的是，点开的不是一张通用的白纸，而是**为这个角色量身定做的一张表单**：占卜师就是「选两名玩家 + 有没有恶魔」，投毒者就是「选一名玩家下毒」。该选几个人、能选谁、要告诉玩家什么，表单里都已经替你想好了，参考答案也按当前盘面算好。说书人不用再在脑子里翻规则书，照着表单一项项填就行——少记一点，就少错一点。这对第一次带局的新手说书人尤其友好。

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/night-list.webp" alt="夜序"><figcaption>夜序按剧本排好</figcaption></figure>
<figure class="bct-shot"><img src="/assets/img/bct/night-step-ft.webp" alt="占卜师"><figcaption>每个角色一张表单，参考答案已经算好</figcaption></figure>
</div>

要告诉玩家的信息，联机时直接发到他的手机上。每条都标着状态，一次发完；推进到白天前如果还有没发的，会先提醒你：

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/night-send-sheet.webp" alt="发送信息"><figcaption>待发送的信息，一次发完</figcaption></figure>
</div>

除了夜晚，一局里的其他环节也各有照应：

<div class="bct">
<div class="bct-screen">
<div class="bct-card">
<div class="bct-cell"><span class="bct-icon t-violet"><i class="fas fa-users-gear"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">配板</span><span class="bct-cell-desc">顶上一直显示参考配置，多选少选都提醒；男爵这类会改配置的角色也会提示</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-red"><i class="fas fa-gavel"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">提名与处决</span><span class="bct-cell-desc">点头像记票，谁上了处决台一目了然</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-green"><i class="fas fa-tablet-screen-button"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">大屏双栏</span><span class="bct-cell-desc">用 iPad 或电脑打开，魔典和操作并排，摆在桌上更顺手</span></div></div></div>
</div>
</div>
</div>

### 本地模式：说书人带线下局

不建房间，一台手机记下整局。这是我自己用得最多的模式，也是最早那个 iOS 小工具的直系后代。魔典和联机是同一套：夜序清单、角色表单、配板、提名处决，上面讲的都一样。

不一样的是，玩家手机上什么都没有，所以「发身份」和「告诉玩家信息」这两件事换了办法。

**发身份：线下盲抽。** 不用再手写纸条、扣 token。手机在桌上传一圈，每个人选一个 token，翻开看自己的身份，看完盖回去交给下一个人；酒鬼翻开看到的是他「以为」的角色。抽完交还说书人，身份直接写进座位。

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/blind-pick.webp" alt="盲抽选 token"><figcaption>选一个 token，抽走的暗下去</figcaption></figure>
<figure class="bct-shot"><img src="/assets/img/bct/blind-done.webp" alt="盲抽结束"><figcaption>抽完交还说书人，写入座位</figcaption></figure>
</div>

**告诉玩家信息：整屏展示。** 夜里叫醒一个人，不用再比手势、指来指去。把要说的拼成一张卡片，点「整屏展示」，手机转过去给他看：大字、深色底，夜里也不刺眼；卡片上不写能力名，旁边的人瞄到也看不出是谁的信息；一次要给好几个人看时，下一张先盖住，拿到对方面前再点开。

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/local-show.webp" alt="整屏展示"><figcaption>大字卡片，转过去给他看</figcaption></figure>
<figure class="bct-shot"><img src="/assets/img/bct/local-show-cover.webp" alt="下一张先盖住"><figcaption>下一张先盖住，不怕被顺眼看到</figcaption></figure>
</div>

### 线下信息册：给玩家的小本子

如果说书人用的是实体魔典，玩家可以打开「线下信息册」，按座位记下说书人给的信息、别人的宣称、自己的猜测、谁死了、谁提名了谁。

默认的看法是一张**圆桌**，就是平时在纸上画的那个圈：头像是你猜他的角色（没猜就是他宣称的），外圈颜色是你猜的阵营，死了的人变淡，死人票还没用的标着「票」。另外还能按时段看、按玩家看（点开某个人，所有提到他的条目都列出来），以及对着角色表看。

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/notebook-table.webp" alt="线下信息册"><figcaption>自己的魔典：猜的角色、猜的阵营、谁还有死人票</figcaption></figure>
</div>

打完把真实身份填进去，它会把你的猜测一条条对答案。这些记录只存在你自己的手机上，不上传。

## 一局之外

<div class="bct">
<div class="bct-row">
<div class="bct-screen">
<div class="bct-section">
<div class="bct-section-title">我的对局</div>
<div class="bct-card">
<div class="bct-cell"><span class="bct-icon t-blue"><i class="fas fa-clock-rotate-left"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">复盘</span><span class="bct-cell-desc">按时段回看，切到第一晚，魔典就回到第一晚的样子</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-amber"><i class="fas fa-image"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">战报海报</span><span class="bct-cell-desc">发给朋友，点开就能看完整复盘</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-red"><i class="fas fa-star"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">MVP 与打分</span><span class="bct-cell-desc">联机局投本局 MVP，给说书人打一到五星</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-green"><i class="fas fa-chart-pie"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">我的战绩</span><span class="bct-cell-desc">胜负、阵营胜率和 MVP</span></div></div></div>
</div>
</div>
</div>
<div class="bct-screen">
<div class="bct-section">
<div class="bct-section-title">剧本</div>
<div class="bct-card">
<div class="bct-cell"><span class="bct-icon t-blue"><i class="fas fa-layer-group"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">剧本库</span><span class="bct-cell-desc">搜剧本、看角色和夜晚行动顺序，常玩的收藏</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-amber"><i class="fas fa-file-import"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">导入与自建</span><span class="bct-cell-desc">导入剧本 JSON，或从官方角色里挑阵容自建</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-violet"><i class="fas fa-book"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">角色百科</span><span class="bct-cell-desc">在演示盘面上直接试角色能力，比读文字好懂</span></div></div></div>
</div>
</div>
</div>
</div>
</div>

一局结束时，它会按规则判定胜负，但宣布的按钮在说书人手里。宣布之后是结果页，可以分享战绩、生成战报图：

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/game-over.webp" alt="游戏结束"><figcaption>规则判定，说书人宣布</figcaption></figure>
<figure class="bct-shot"><img src="/assets/img/bct/game-result.webp" alt="结果页"><figcaption>分享战绩、战报图、再来一局</figcaption></figure>
</div>

小程序里有个「路线图」，能看到接下来要做什么，也能给想要的功能投票；有问题或新想法，欢迎在「建议与意见」里留言，或者直接在评论区告诉我。

{% include bct-qr.html variant="end" %}

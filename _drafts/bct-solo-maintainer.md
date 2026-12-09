---
title: "幕后篇：一个人维护一个小程序"
categories: ['染魔典助手', '幕后']
bct: true
image:
  path: /assets/img/bct/cover-solo.webp
  position: 100% 50%  # 首页列表缩略图靠右裁，露出手机
---

染魔典助手从头到尾只有我一个人在做：设计、写代码、发版、回反馈，都是一个人。

一个人的时间就那么多，所以这件事能做下去，靠的不是更拼命，而是**把能交出去的都交出去**：发版交给流水线，排优先级交给大家投票，写代码交给 AI。这一篇讲讲这三件事。

{% include bct-qr.html %}

先放几个数字。从 2026 年 1 月开始到现在（12 月）：

<div class="bct">
<div class="bct-screen wide">
<div class="bct-card">
<div class="bct-cell"><span class="bct-icon t-blue"><i class="fas fa-code-commit"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">1128 次提交</span><span class="bct-cell-desc">合并了 368 个改动（其中 122 次是发版机器人的自动提交）；最近 30 天里有 22 天在提交</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-green"><i class="fas fa-mobile-screen"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">50 个小程序版本</span><span class="bct-cell-desc">3 月以来从 0.13.1 发到 0.14.25；服务端另外发了 20 个版本</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-violet"><i class="fas fa-robot"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">八成提交有 AI 署名</span><span class="bct-cell-desc">1128 次里有 902 次是和 Claude 一起写的</span></div></div></div>
</div>
</div>
</div>

## 发版：交给流水线

一个人维护，最怕的是「发版」变成一件需要专门腾出半天的事。一旦发版麻烦，就会攒着改动一起发，出了问题也不知道是哪一处引起的。所以我把发版拆成了尽量小、尽量自动的几步：

<div class="bct">
<div class="bct-screen wide">
<div class="bct-card">
<div class="bct-cell"><span class="bct-icon t-gray">1</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">一个改动，一次提交</span><span class="bct-cell-desc">服务端、小程序、管理后台在同一个仓库里，一个需求涉及几端就在一起改、一起合并</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-blue">2</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">服务端自动上线</span><span class="bct-cell-desc">合进主干就自动部署；等线上报出的正是这次的提交，才算部署完成</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-violet">3</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">小程序自动打包</span><span class="bct-cell-desc">改动自动攒成一个「待发版本」：每更新一次，就上传一版开发版、算好包体积、写好版本说明草稿</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-amber">4</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">手机上试一遍</span><span class="bct-cell-desc">在自己手机上打开开发版走一遍，满意了再定版</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-green">5</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">提审、发布</span><span class="bct-cell-desc">这一步在微信后台手动完成</span></div></div></div>
</div>
</div>
</div>

版本号、更新日志都是从每次提交的说明里自动生成的。小程序设置里的「版本」页，能看到每一版改了什么，用的就是这份说明。

中间有一条规矩一直守着：**服务端先上线，小程序后发，而且服务端要一直兼容旧版本。** 网页刷新一下就是新版，小程序不一样：发了新版，很多人手机里跑的还是几周前的旧版。如果服务端改了接口却不兼容旧版，这些人打开就会出错。

## 排优先级：交给大家

一个人能做的事有限，做什么、先做什么，最好让真正在用的人来决定。

小程序里有两个入口：「建议与意见」和「路线图」。

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/feedback-mine.webp" alt="我的反馈"><figcaption>每条反馈我都会回；纳入路线图的会标出来（示例内容）</figcaption></figure>
<figure class="bct-shot"><img src="/assets/img/bct/roadmap.webp" alt="路线图"><figcaption>路线图上点「想要」，帮我排优先级（示例内容）</figcaption></figure>
</div>

一条建议大概会这样走：

1. 你在「建议与意见」里写下来，可以附图。
2. 我用「魔典助手」的名义回复，有时会追问细节。你也可以接着回，像一段很慢的对话。
3. 如果是值得做的功能，我会把它挂到路线图的某一项上。你的反馈下面会出现「已纳入路线图」，并且跟着那一项变成「开发中」「已上线」。
4. 路线图上每一项都能点「想要」，也能看到有多少条反馈提到它。想要的人多、提到的反馈多，就往前排。
5. 上线以后，我回到当初那条反馈下面告诉你。

规则方面的问题走另一条路：说书人在操作页点「这里不对」，会带上整局记录直接到我这里，详见[上一篇](/posts/bct-behind-a-character/)。

回反馈很花时间，但这是我觉得最值得的时间：只有在这里，才能知道大家实际是怎么用它的、卡在了哪里。

## 写代码：交给 AI

上面那个「八成」不是夸张。现在染魔典助手的大部分代码，是我和 Claude（Anthropic 的 AI）一起写的：我说清楚要什么、为什么，它去读代码、改代码、跑检查，我看改动、在手机上试，再决定合不合并。

从今年 4 月开始这样合作，到现在有几点体会。

**把规矩写下来。** AI 每次开始工作时，并不记得上次聊过什么。所以仓库里有一份写给它看的规则：代码该放在哪里、发版的顺序、哪些命令不能随便跑……甚至包括[设计篇](/posts/bct-remind-not-decide/)里的那条「只提醒，不替说书人判定」。一条决定只要写进去，以后就不用每次重新解释。

**把流程写成「技能」。** 像「把一个新剧本做成剧本包」这种十几步的流程，我写成了一份操作手册，AI 拿到一个剧本文件，就能照着从头走到尾：拆能力、出包、回译检查、模拟对局，最后交给我审。

**我留在手里的。** 有几件事我不交出去：

- **做什么。** 功能取舍、交互细节，最后都是我拍板。AI 能给出很好的方案，但它不知道哪个功能是十个说书人都在要的。
- **规则判断。** 某个角色到底该怎么结算，要对着规则书、对着社区的讨论来定，不能靠「看起来合理」。
- **碰线上的操作。** 线上数据、发布、提审，都是我自己动手。

就连这个系列里的截图，也是 AI 帮我做出来的：它按小程序的真实界面，在网页里搭出一模一样的画面，再批量导出图片——和做宣传片用的是同一套。

## 最后

一个人做产品，最大的限制不是技术，而是注意力。把发版、排序、写代码这些能交出去的交出去以后，我的时间大部分花在了两件事上：想清楚下一步做什么，和读大家的反馈。

如果你有想要的功能，或者觉得哪里不顺手，「建议与意见」里说一声，我都会看到。

{% include bct-qr.html variant="end" title="有想法，告诉我" desc="「建议与意见」里的每一条，我都会回。" %}

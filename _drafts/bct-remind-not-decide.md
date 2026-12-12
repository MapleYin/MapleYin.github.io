---
title: "设计篇：它只提醒，不替你判定"
categories: ['染魔典助手', '设计思路']
bct: true
image:
  path: /assets/img/bct/cover-design.webp
  position: 100% 50%  # 首页列表缩略图靠右裁，露出手机
---

做染魔典助手的时候，最常被问到的一句话是：「既然规则都录进去了，为什么不让它自动判？」

程序最擅长的就是「判」：投票够不够、能力生不生效、谁赢了，算一下就有结果。染魔典助手也确实都算了，但算出来以后，它几乎从不自己动手，而是**把结果摆给说书人，由说书人点头**。[总览](/posts/bct-overview/)里提过这条线，这一篇讲讲为什么这么守着它。

{% include bct-qr.html %}

## 理由一：自动判定会暴露身份

先看一个最直接的例子。管家的能力是：每晚选一个「主人」，第二天只有主人投票时，管家才能投票。

如果让程序来执行这条规则，最自然的做法是：主人没举手，管家的手就举不起来。可这样一来，**全桌都看到有个人的手被系统按住了**——他是管家，一目了然。

线下局里的真实情况是：管家违规投了票，这一票照样算，说书人事后私下提醒他一句。没人看得出来。所以染魔典助手这样处理：

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/day-butler-hint.webp" alt="管家投票的说书人提示"><figcaption>票照记，提示只有说书人看得到</figcaption></figure>
</div>

- 管家照常举手，票照常记。
- 说书人的提名页上方多一条黄色的「说书人提示」：管家投了，主人没投，这一票不该计。
- 要不要私下提醒他、要不要把这一票减掉，说书人决定。
- 这条提示**只在说书人的手机上**，不下发给任何玩家。

狂热者、魔像这类会改变提名和投票规则的角色，都是同一个处理方式。

提名本身的基本规则也一样：每人每天只能提名一次、只能被提名一次，死了的人不能提名。不符合的座位在选择时会变淡，但**说书人执意要选，仍然可以选中**——总有规则之外的情况，比如某个剧本里的特殊角色，或者桌上大家临时商量好的规矩。

## 理由二：规则本来就留给说书人

血染钟楼的规则书里，有大量「由说书人决定」的地方。程序如果替说书人决定了，就等于改了规则。

**醉酒和中毒**是最常见的。一个中毒的玩家发动能力，按规则这次不产生效果，但说书人照样要给他信息，而且信息可以是假的。染魔典助手会拦下来问一句：

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/night-impaired.webp" alt="发动者失能"><figcaption>按规则作废是默认，照常生效也是一个选项</figcaption></figure>
<figure class="bct-shot"><img src="/assets/img/bct/night-protect-ask.webp" alt="能力生效吗"><figcaption>要不要拦下，一条条问</figcaption></figure>
</div>

「作废（按规则）」是蓝色的默认按钮，旁边还有「照常生效（说书人裁定）」。选了后者，时间线上会记一笔「本应失效，说书人裁定照常生效」，后面的盘面跟着重算。

**被误认**也是。陌客可能被当作恶魔、间谍可能被当作善良，规则写的是「可能」：每一次判定都由说书人单独决定，同一晚对不同角色可以不一样。染魔典助手只在相关的时候标出「可能被当作」，不会替你掷骰子。

**能力之间的拦截**也是。恶魔要杀的人是士兵、被僧侣守护着，这一刀生不生效，它会列出来问「能力生效吗？」，并且按规则给出建议，最后点哪个由说书人选。

## 理由三：程序不知道全部

就算不考虑身份和裁量，程序也不可能知道桌上发生的一切：

- 有些角色的能力只是一段文字，还没有完全建模。
- 有的角色能改写胜负规则——比如无神论者，或者让善良不能获胜的镜像双子。
- 线下局里，有些事根本没录进手机。

所以胜负也只「提示」不「结束」。比如恶魔全部死亡时，屏幕中间会弹出一个大框：

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/game-over.webp" alt="游戏结束"><figcaption>预选判定的一方，宣布的按钮在说书人手里</figcaption></figure>
<figure class="bct-shot"><img src="/assets/img/bct/day-block-execution.webp" alt="今天还没有处决"><figcaption>天黑前问一句：是不是忘了处决？</figcaption></figure>
</div>

- 判定依据一条条列出来，预选好获胜的一方。
- 说书人点「宣布」才真正结束，也可以改选另一方，或者「继续游戏」。
- 选了继续，**同一个局面不会再问**，局面变了才会再弹出来。

规则判定的结局不能点遮罩关掉，得明确选一个，免得手滑漏看。天黑前处决台上还有人、却没执行处决，也是同样的思路：问一句「是不是忘了执行处决？」，「处决」和「不处决，进入下一夜」两个按钮都在。

## 那它到底做什么？

说了这么多「不做」，染魔典助手做的事其实一点不少，只是换了个方式：

<div class="bct">
<div class="bct-screen wide">
<div class="bct-card">
<div class="bct-cell"><span class="bct-icon t-amber"><i class="fas fa-bell"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">算出该提醒什么</span><span class="bct-cell-desc">管家违规投票、天黑前没处决、恶魔全死了——在对的时候提一句</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-blue"><i class="fas fa-wand-magic-sparkles"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">按规则给出默认值</span><span class="bct-cell-desc">票数达标默认上处决台、中毒默认作废、胜负预选判定的一方，点一下就能改</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-green"><i class="fas fa-book"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">记下说书人的裁定</span><span class="bct-cell-desc">裁定了什么、为什么，写进时间线；之后的盘面按裁定重算</span></div></div></div>
</div>
</div>
</div>

还有一类提醒是**一直挂着的**。有的角色带着要说书人持续留意的规则，比如提线木偶「必须与恶魔邻座」、涡流「镇民得到的信息都是错的」，它们会常驻在说书人的界面上；持有者死了或者失去能力，提醒自动消失。

大多数时候，说书人只是顺着默认值往下点，和「自动判定」几乎一样快。区别只在少数特殊情况：这时候说书人有一个可以越过的出口，而不是被程序拦住。

## 提醒也要克制

「只提醒」还有另一半：提醒给谁看、写什么，同样要小心。

- **说书人提示只给说书人。** 联机时玩家的手机上永远看不到「管家投了不该投的票」这种话。
- **发给玩家的信息不带能力名。** 信息卡上写的是「2 号和 6 号之中有一个是图书管理员」，不写「洗衣妇的信息」。线下整屏展示时，旁人瞄一眼能力名就知道拿手机的人是谁了。
- **玩家自己的工具里，身份也藏着。** 线下信息册里「邪恶信息」的入口每个人都有，自己的角色默认盖住——这些在[线下篇](/posts/bct-offline/)里讲过。

## 最后

血染钟楼最迷人的地方之一，是说书人可以「讲故事」：同样的规则，不同的说书人会带出完全不同的一局。染魔典助手想做的，是把记规则、管状态这些累活接过来，而**讲故事的那支笔，一直留在说书人手里**。

{% include bct-qr.html variant="end" title="规则交给手机，故事留给你" desc="下一局说书，试试让它替你记。" %}

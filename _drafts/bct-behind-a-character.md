---
title: "幕后篇：一个角色是怎么做进小程序的"
categories: ['染魔典助手', '幕后']
bct: true
image:
  path: /assets/img/bct/cover-behind.webp
  position: 100% 50%  # 首页列表缩略图靠右裁，露出手机
---

染魔典助手的角色库里现在有 479 个角色，其中 239 个能自动结算：夜里轮到谁、他能选谁、选完以后盘面怎么变，都由小程序算好。剩下的一半暂时是「手动」的。

这一篇不讲代码，只讲一个角色从一段能力文字，变成小程序里能跑的东西，中间经过了什么。

{% include bct-qr.html %}

## 为什么不能每个角色单独写

最直接的做法，是给每个角色写一段专门的逻辑：管家是管家的写法，占卜师是占卜师的写法。几个角色时这样很快，但血染钟楼有两个特点，让这条路走不通：

- **角色太多，还在不断增加。** 官方角色就有几百个，各个平台上的自制剧本更是层出不穷。
- **角色之间会互相影响。** 中毒让能力失效，僧侣挡下恶魔的刀，哲学家能拿走别人的能力，有些角色同场还有专门的相克规则。每个角色单独写，就得一对一对地处理它们怎么互相影响——组合数会爆炸。

所以染魔典助手走的是另一条路：**做一套通用的积木，每个角色都只是积木的拼法。** 中毒、拦截、获得能力这些机制是积木本身的性质，任何角色拼出来都自动带着。理想情况下，加一个新角色不需要改一行程序。

## 拆开一个角色：管家

以[设计篇](/posts/bct-remind-not-decide/)里提过的管家为例。他的能力原文是：

> 每个夜晚，你要选择除你以外的一名玩家：明天白天，只有他投票时你才能投票。

拆成积木，大概是这样：

<div class="bct">
<div class="bct-screen wide">
<div class="bct-card">
<div class="bct-cell"><span class="bct-icon t-violet"><i class="fas fa-moon"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">什么时候</span><span class="bct-cell-desc">每个夜晚，按夜序轮到他</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-blue"><i class="fas fa-hand-pointer"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">选什么</span><span class="bct-cell-desc">一名玩家，不能是自己</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-green"><i class="fas fa-bolt"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">发生什么</span><span class="bct-cell-desc">给被选的人放一个「主」标记，持续到第二天；管家死了或失去能力就失效</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-gray"><i class="fas fa-pen"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">记成一句话</span><span class="bct-cell-desc">时间线上写「选择 3号投毒者 为主人」</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-amber"><i class="fas fa-bell"></i></span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">提醒说书人</span><span class="bct-cell-desc">提名投票时，管家投了、主人没投，就在说书人那边提示一句</span></div></div></div>
</div>
</div>
</div>

每一块都不是为管家专门做的：

- 「每个夜晚」和「首个夜晚」「被提名时」「死亡时」一样，是一种**触发时机**。
- 「选一名不是自己的玩家」是一种**输入**；占卜师的「选两名玩家」、送葬者的「不用选」也都是。
- 「放一个标记」是一种**效果**；还有改变存活、改角色、改阵营、给出信息等等。
- 「投票时提示一句」是一种**说书人提示**，可以带上什么时候出现的条件——[设计篇](/posts/bct-remind-not-decide/)里那张截图就是它。

换一个角色，比如占卜师，就是「每个夜晚 + 选两名玩家 + 告诉他其中有没有恶魔」。他还会多一样东西：**建议**。小程序按盘面算出「有」还是「没有」，帮说书人预选好；陌客可能被当作恶魔这种情况，留给说书人决定。

## 后台里，它长这样

上面那张拆解图不是比喻。打开管理后台，管家的「选择主人」就是这样一页表单，从上往下，正好对应那几块积木。

**什么时候。** 右边「发动条件」：阶段触发、夜晚、每晚、只有持有者能发动。下面两个勾选项是规则里常见的变化——「即使已经死亡也能发动」（守鸦人这类），「可以选择不发动」（刺客这类一局一次的）。

<figure class="bct-desk"><img src="/assets/img/bct/admin-ability-basic.webp" alt="能力编辑页：基本信息和发动条件" loading="lazy"><figcaption>左边是给人看的名称和原文，右边是给程序看的发动条件</figcaption></figure>

**选什么。** 「共同输入」里加一项「主人」：类型是玩家、固定选 1 名、由发动者自己选、在环形的座位图上点。「谁来选」这一项决定了联机时这个选择能不能直接发到玩家手机上，让管家自己点。

<figure class="bct-desk dialog"><img src="/assets/img/bct/admin-ability-input.webp" alt="编辑输入：主人" loading="lazy"><figcaption>一个输入：选谁、选几个、谁来选</figcaption></figure>

**发生什么、记成一句话。** 一个能力可以有好几个「分支」（占卜师就有「有恶魔」「没有恶魔」两个），管家只有一个。分支里配两样东西：时间线上怎么写——三个片段拼成「选择 ＿ 为主人」，中间那块填刚才选的人；以及效果——给这名玩家「增删标记」，「持续」到条件不再成立。

<figure class="bct-desk dialog"><img src="/assets/img/bct/admin-ability-branch.webp" alt="编辑分支：时间线展示和效果" loading="lazy"><figcaption>时间线上的一句话，和真正改变盘面的效果，分开配</figcaption></figure>

**提醒说书人。** 最后是「说书人提示」：写好提示文字，选在「记提名 / 投票时」就地提醒。旁边那行小字把设计篇的原则写进了表单里：只提醒说书人、不拦票，系统替他拦下反而会暴露身份。

<figure class="bct-desk"><img src="/assets/img/bct/admin-ability-hint.webp" alt="说书人提示" loading="lazy"><figcaption>提示什么、在什么场合出现</figcaption></figure>

什么时候算「管家投了、主人没投」，是一段条件判断。这部分比较复杂，后台会尽量用可视化的方式编辑，表达不了的才写成条件表达式，保存时服务端会再检查一遍写得对不对。

配完以后，详情页最上面就是下文要讲的**回译对照**：左边是能力原文和这个角色的规则要点，右边是把刚才这些配置「说回」的中文。两边对得上，右上角显示「没有提醒」：

<figure class="bct-desk"><img src="/assets/img/bct/admin-ability-review.webp" alt="回译对照" loading="lazy"><figcaption>左边是原文，右边是配置说回的中文</figcaption></figure>

这些配出来的都是数据，不是程序。加一个新角色不用改小程序和服务端的代码，在这几页表单（或者内容一样的配置文件）里把他的能力拼出来就行。

## 积木不够的时候

总会遇到现有积木表达不了的角色。这时候我先问的不是「这个角色怎么做」，而是「**这是一种什么机制**」。

举个例子：做胜负判定时遇到了一批「例外」——无神论者可以打破规则；镜像双子在场时善良不能获胜；主谋让恶魔被处决后游戏还能再进行一天。

最省事的写法是在判定里加三个特例。但它们其实是同一种机制：**某个能力会改写胜负规则**。所以我在积木里加了一项「改写胜负」：能力可以声明「暂停某条胜负规则」「阻止某一方获胜」「交换结果」，以及在什么条件下生效。三个角色各自拼上这块积木，以后再有类似的角色，也不用再改程序。

这是整个角色库最花时间的地方，也是它能撑到几百个角色的原因。

## 一个新剧本，从收到到上线

有人发来一个新剧本（通常是集石、Bloodstar 或官方魔典导出的文件），大概会经过这几步：

<div class="bct">
<div class="bct-screen wide">
<div class="bct-card">
<div class="bct-cell"><span class="bct-icon t-gray">1</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">先让它能开</span><span class="bct-cell-desc">直接导入，库里没有的角色按「文字角色」收录。夜里照样按顺序叫到他，说书人看得到提示，只是结算要自己记——小程序里标着「手动」</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-violet">2</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">用积木拼能力</span><span class="bct-cell-desc">已有的角色直接复用；新角色按上面的方式拆开、拼好，再定下他在全局夜序里的位置</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-blue">3</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">回译检查</span><span class="bct-cell-desc">把拼好的配置「翻译」回中文，和能力原文并排对一遍</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-amber">4</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">预演和模拟对局</span><span class="bct-cell-desc">在本地完整导入一遍，再跑几段模拟的对局场景</span></div></div></div>
<div class="bct-cell"><span class="bct-icon t-green">5</span><div class="bct-cell-body"><div class="bct-cell-main"><span class="bct-cell-title">导入上线</span><span class="bct-cell-desc">在管理后台上传，不用等小程序发版</span></div></div></div>
</div>
</div>
</div>

第 1 步保证了任何剧本都能先玩起来，哪怕一半角色还没建模。这也是为什么库里有一半角色是「手动」的：它们能用，只是还没变成积木。

第 3 步是最近加的，也是我最喜欢的一步。能力文字是给人读的，配置是给程序读的，两者对不对得上，光看配置很难看出来。所以出包时会把每个能力「说回」成一句中文：什么时候触发、能选谁、有哪些分支、效果是什么，摆在原文旁边。再加上几条自动检查，专门抓最容易配错的地方：

- 原文没说「存活的」，配置却只让选活人；
- 「每个夜晚*」（带星号）首夜不该醒，「首个夜晚」只在首夜；
- 「每局限一次」却没设次数；
- 原文选几名玩家，和配置里能选的人数对不上。

第 4 步的模拟对局，每个新角色至少要验证：该醒的时候能发动、不该醒的时候不能；能选的人对不对；建议准不准；效果什么时候出现、什么时候消失；遇到死亡、提名这些事件时有没有反应。

## 上线以后：从对局里找问题

检查得再仔细，也总有漏掉的。真正的检验是说书人在真实对局里用。

如果说书人觉得某个能力算得不对，可以在操作页最下面点「这里不对」：

<div class="bct-shots">
<figure class="bct-shot"><img src="/assets/img/bct/report-wrong.webp" alt="这里不对"><figcaption>一句话就够，选填</figcaption></figure>
</div>

写一句哪里不对（也可以不写），上报时会自动带上这局的完整记录：每个座位是什么角色、到这一步之前发生了什么。我在后台逐条看，能把当时的局面原样还原出来复现，不用来回追问「当时是什么情况」。上报只用来排查，不会改动对局。

还有一类线索不需要任何人上报：**说书人的裁定本身就是反馈。**

[设计篇](/posts/bct-remind-not-decide/)里说过，小程序只提醒、不替说书人判定，说书人可以越过默认值。我会定期扫一遍结束的对局（只读，只看操作记录）：

- 某个能力总被说书人裁定「不生效」——多半是生效条件写宽了。
- 小程序问「要不要拦下」，说书人总选不拦——匹配条件可能不对。
- 某个能力之后，说书人总要手动补一笔（改存活、改角色）——多半是条件写窄了，该自动算的没算出来。

同一份统计也会告诉我：哪些「手动」角色被用得最多，下一个该先给谁建模。

找到问题后，修的方式是给那个能力打一个**补丁**，只改出错的那一处，不推倒重来。改了什么、为什么改，都留着记录。

## 最后

现在库里还有一半角色是「手动」的，积木也还在长。如果你在对局里遇到算得不对的地方，点一下「这里不对」就是最大的帮助；想让哪个剧本、哪个角色先建模，也欢迎在「建议与意见」里告诉我。

{% include bct-qr.html variant="end" title="遇到不对，点一下就好" desc="每一条上报，都会变成角色库里的一个补丁。" %}

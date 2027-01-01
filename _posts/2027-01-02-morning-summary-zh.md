---
layout: default
title: "Horizon 早报: 2027-01-02 (ZH)"
date: 2027-01-02 08:30:00 +0800
edition: "morning"
edition_label: "早报"
lang: "zh"
---

{% raw %}
> 从 295 条内容中筛选出 37 条重要资讯。

---

**科技尝鲜雷达**
1. [motty 开源：SSH、桌面控制、AI 合一](#item-taste-radar-1) ⭐️ 8.0/10
2. [MiniCPM-o：看、听、说，还能思考行动](#item-taste-radar-2) ⭐️ 8.0/10
3. [Shannon AI 渗透测试：真打漏洞再上线](#item-taste-radar-3) ⭐️ 8.0/10
4. [NVIDIA 放出 Agent 技能评估框架](#item-taste-radar-4) ⭐️ 8.0/10
5. [raea 开源引擎：AI 做视频、3D、游戏](#item-taste-radar-5) ⭐️ 8.0/10
6. [HyperFrames 开源 AI 视频编辑](#item-taste-radar-6) ⭐️ 8.0/10
7. [GenOffice：开源本地 AI 办公套件](#item-taste-radar-7) ⭐️ 8.0/10
8. [AirSend 开源：安卓动态照片直转实况](#item-taste-radar-8) ⭐️ 8.0/10
9. [宋体笔顺库开源：1.1 万字拆成 13 万笔](#item-taste-radar-9) ⭐️ 8.0/10
10. [巡影 2.0 发布：六大网盘接入私人影院](#item-taste-radar-10) ⭐️ 8.0/10
11. [Windfall 打通 M4 外接显卡](#item-taste-radar-11) ⭐️ 8.0/10
12. [react-bits 开源动画组件库走红](#item-taste-radar-12) ⭐️ 7.8/10
13. [PurePixel 开源：PNG 脱敏不上传](#item-taste-radar-13) ⭐️ 7.8/10
14. [Maglev 开源下载器：种子视频全包](#item-taste-radar-14) ⭐️ 7.6/10
15. [Unsloth：本地训练 LLM 与扩散模型](#item-taste-radar-15) ⭐️ 7.5/10
16. [FounderOS 开源：一人公司 AI 指挥中心](#item-taste-radar-16) ⭐️ 7.5/10
17. [WorldMonitor 开源情报看板：API + MCP](#item-taste-radar-17) ⭐️ 7.5/10
18. [XPie 免费开源：X 创作者备份与互动插件](#item-taste-radar-18) ⭐️ 7.5/10
19. [Mearl 3.16：复用登录态直调接口](#item-taste-radar-19) ⭐️ 7.5/10
20. [可裁剪 Vue 后台与 7.4KB 埋点 SDK 开源](#item-taste-radar-20) ⭐️ 7.5/10
21. [Pocock 的 Agent 技能库登日榜](#item-taste-radar-21) ⭐️ 7.0/10
22. [llmfit：一条命令筛出本机能跑的模型](#item-taste-radar-22) ⭐️ 7.0/10
23. [The Georgia 字体限免：$15→0](#item-taste-radar-23) ⭐️ 7.0/10
24. [HT Work Focus 限时免费领取](#item-taste-radar-24) ⭐️ 7.0/10
25. [苹果新年大促：Mac 最高直降 300 美元](#item-taste-radar-25) ⭐️ 7.0/10
26. [特斯拉 Robotaxi 车顶内置星链](#item-taste-radar-26) ⭐️ 6.5/10

**B 圈热点雷达**
1. [Relay 协议疑遭攻击，损失约 1090 万美元](#item-crypto-radar-1) ⭐️ 9.0/10
2. [Relay 被盗约 1090 万美元，撤销闲置授权](#item-crypto-radar-2) ⭐️ 9.0/10
3. [Relay 被指密钥复用，损失约 1090 万美元](#item-crypto-radar-3) ⭐️ 9.0/10
4. [Relay 确认遭攻击，暂停全部支持链](#item-crypto-radar-4) ⭐️ 9.0/10
5. [Relay 遭攻击，损失约 1090 万美元](#item-crypto-radar-5) ⭐️ 9.0/10
6. [Strategy 净买入 182,503 枚 BTC](#item-crypto-radar-6) ⭐️ 8.0/10
7. [BTC、ETH 年度重挫，数字人民币地位入法](#item-crypto-radar-7) ⭐️ 8.0/10
8. [早期矿工转移 1.54 万枚 BTC](#item-crypto-radar-8) ⭐️ 8.0/10
9. [币安据报迁移 34.05 万枚 BTC 至更安全地址](#item-crypto-radar-9) ⭐️ 8.0/10
10. [美国现货比特币 ETF 首次年度净流出 73 亿美元](#item-crypto-radar-10) ⭐️ 8.0/10
11. [美国称查扣近 4.75 亿美元伊朗加密资产](#item-crypto-radar-11) ⭐️ 8.0/10

---

## 科技尝鲜雷达

<a id="item-taste-radar-1"></a>
### [motty 开源：SSH、桌面控制、AI 合一](https://github.com/t8y2/motty) ⭐️ 8.0/10

t8y2 开源的 motty 把 SSH、SFTP、端口转发、VNC/RDP 远程桌面、AI 助手和 MCP 集成进同一个原生窗口。它采用 Go 编写并基于 Viva，不使用 WebView；除桌面端外，还能通过 Docker 在浏览器中运行。GitHub 当前已有 6,836 星，单日新增 160 星。

github · t8y2 · 1月1日 20:12

**「看点与玩法」** 远程运维时不用在多个客户端之间来回切换，命令行、文件传输、端口映射和图形桌面都集中在一处，AI 助手与 MCP 也装进了同一工具。Docker 版则提供了浏览器访问方式。

**标签**: `#新鲜软硬件`, `#开源工具`, `#远程运维`, `#MCP`, `#Go`

---

<a id="item-taste-radar-2"></a>
### [MiniCPM-o：看、听、说，还能思考行动](https://github.com/OpenBMB/MiniCPM-o) ⭐️ 8.0/10

OpenBMB 的 MiniCPM-o 登上 GitHub 每日趋势榜，主打让 AI 边看、边听、边说，同时思考和行动。项目采用 Python 编写，累计获得 28,309 星，单日新增 365 星。

github · OpenBMB · 1月1日 20:12

**标签**: `#AI上新`, `#多模态AI`, `#GitHub热门`, `#开源项目`

---

<a id="item-taste-radar-3"></a>
### [Shannon AI 渗透测试：真打漏洞再上线](https://github.com/KeygraphHQ/shannon) ⭐️ 8.0/10

KeygraphHQ 在 GitHub 推出 Shannon，一款面向 Web 应用与 API 的 AI 渗透测试工具。它会分析源码、寻找攻击路径，并实际执行漏洞利用来验证安全风险。项目采用 TypeScript，GitHub 页面显示累计 56,369 星，当日新增 450 星。

github · KeygraphHQ · 1月1日 20:12

**「看点与玩法」** Shannon 把源码分析和真实攻击验证串成一条流程：先从代码中定位攻击向量，再针对 Web 应用与 API 执行利用，重点是确认漏洞确实能被触发，而非停留在发现层面。

**标签**: `#AI上新`, `#AI安全`, `#渗透测试`, `#TypeScript`, `#GitHub热门`

---

<a id="item-taste-radar-4"></a>
### [NVIDIA 放出 Agent 技能评估框架](https://github.com/NVIDIA/SkillEvaluator) ⭐️ 8.0/10

NVIDIA 在 GitHub 放出 SkillEvaluator，一套面向 AI Agent 技能与插件的多层评估框架。它集成了质量门禁、安全扫描、兼容性检查、语义重叠检测、合成评测数据生成和真实 Agent 行为评测，并提供可复用的 CI 模板，方便接入其他仓库。项目采用 Python 编写，目前累计获得 5,720 颗星，当日新增 153 颗。

github · NVIDIA · 1月1日 20:12

**「看点与玩法」** 它不只检查技能能否运行，还会分析技能对 Agent 行为的实际影响，并排查安全风险和技能间重复。维护 Agent 技能库或插件生态的团队，可以把这类检查直接变成提交代码时的 CI 门禁。

**标签**: `#AI上新`, `#Agent评估`, `#安全扫描`, `#CI模板`

---

<a id="item-taste-radar-5"></a>
### [raea 开源引擎：AI 做视频、3D、游戏](https://github.com/shinyobjectz/raea) ⭐️ 8.0/10

GitHub 开源项目 raea（Render Anything Engine）主打“告诉 AI 想做什么”：用 TypeScript、Solid 和 Three.js 制作视频、动态图形、3D 与游戏。渲染直接跑在用户自己的 GPU 上，支持 macOS、Linux 和 Windows。仓库目前获得 10,226 颗星，单日新增 1,125 颗。

github · shinyobjectz · 1月1日 20:12

**标签**: `#AI上新`, `#开源引擎`, `#TypeScript`, `#本地GPU渲染`

---

<a id="item-taste-radar-6"></a>
### [HyperFrames 开源 AI 视频编辑](https://github.com/heygen-com/hyperframes) ⭐️ 8.0/10

HeyGen 开源了 HyperFrames，一款代码式 AI 视频编辑器：可用 Claude Code、Codex 或 HyperFrames Studio 编写 HTML，再渲染成 MP4。它既能编辑现有素材，也能创建和重制视频；项目采用 TypeScript，已登上 GitHub 日榜，累计 118,120 星，单日新增 527 星。

github · heygen-com · 1月1日 20:12

**标签**: `#AI上新`, `#开源工具`, `#AI视频编辑`, `#开发者工具`

---

<a id="item-taste-radar-7"></a>
### [GenOffice：开源本地 AI 办公套件](https://github.com/genspark-ai/genoffice) ⭐️ 8.0/10

GenOffice 是 genspark-ai 推出的免费开源 AI 办公套件，内置文档、表格、演示文稿、PDF、Markdown 和 HTML 编辑器，以及 AI Agent。它还提供 genoffice CLI 和 Agent 技能，让 Claude Code、Codex、Cursor 能在本地创建和编辑真实的 .docx、.xlsx、.pptx 文件。软件支持 macOS、Windows 和 Linux，采用自带密钥模式。

github · genspark-ai · 1月1日 20:12

**「看点与玩法」** 对开发者来说，最实用的是 CLI 加 Agent Skill：现有 Claude Code、Codex、Cursor 工作流可以直接处理 Office 文件；不想碰命令行，则可使用内置编辑器和 AI Agent。

**标签**: `#AI上新`, `#开源办公套件`, `#AI Agent`, `#本地Office文件`, `#跨平台`

---

<a id="item-taste-radar-8"></a>
### [AirSend 开源：安卓动态照片直转实况](https://www.v2ex.com/t/1269351#reply0) ⭐️ 8.0/10

个人开发者 CainGar 用 Go 写出跨 macOS、Windows、Linux、Android 和 iOS/iPadOS 的 AirSend：安卓动态照片可与 iPhone 原生 Live Photo 双向转换并直传，同时支持剪贴板同步和大文件传输。代码按 MIT 协议开源，不设账号、不走云端、无统计埋点；iOS/iPadOS 版已在 App Store 全功能免费上架，桌面与安卓安装包可从官网下载。

rss · V2EX 创造 \(独立新作品\) · 1月1日 17:54

**「看点与玩法」** 格式兼容是硬功夫：它会处理小米/ColorOS 的 XMP 偏移漂移、Android 14 UltraHDR 的三段目录和三星私有 SEF 标记；作者称已在小米、vivo、OPPO、三星、Pixel 与 iPhone 上实测互转。传输层采用单条 TLS 1.3 长连接和三队列抢占，剪贴板与控制消息可插队，4 MiB SHA-256 检查点支持断点续传；同一 Tailscale 账号的设备可免确认直收，回到同一 Wi-Fi、awdl0 或 USB 时自动切回物理通道。macOS 可用 \`brew trust evilirving/tap &amp;&amp; brew install --cask evilirving/tap/airsend\` 安装，其他平台见\[官网\]\(https://airsend.onecat.work/\)、\[GitHub\]\(https://github.com/EvilIrving/nsgo-airsend\)或\[App Store\]\(https://apps.apple.com/app/id6852307996?pt=128751560&amp;ct=v2ex&amp;mt=8\)。

**标签**: `#新鲜软硬件`, `#开源工具`, `#跨端传输`, `#Live Photo`, `#Tailscale`

---

<a id="item-taste-radar-9"></a>
### [宋体笔顺库开源：1.1 万字拆成 13 万笔](https://www.v2ex.com/t/1269307#reply12) ⭐️ 8.0/10

Make Me a Songti 已开源：项目把 11,062 个宋体汉字拆成 133,685 个独立笔画，每笔都有 SVG 轮廓和贝塞尔曲线运笔轨迹。它覆盖《通用规范汉字表》全部 8,105 字及 hanzidb.org 高频榜全部 9,933 字，并提供 TypeScript 类型、SVG 笔顺动画播放器和 npm 包。数据集、切分引擎与播放器均已开放，原创数据采用 CC BY 4.0 许可，可通过 npm install makemeasongti 接入。

rss · V2EX 创造 \(独立新作品\) · 1月1日 11:50

**「看点与玩法」** 宋体文件只有整体轮廓，引擎需要用计算几何解决交叉墨迹归属、三角衬线分配、运笔轨迹还原和拆分校验。每个汉字都是独立 JSON，strokes 与 centerline 按笔顺排列；在线 Explorer 可直接输入汉字体验，也适合拿去做教学、书写练习或字体研究。

**标签**: `#新鲜软硬件`, `#开源工具`, `#汉字笔顺`, `#SVG动画`, `#TypeScript`

---

<a id="item-taste-radar-10"></a>
### [巡影 2.0 发布：六大网盘接入私人影院](https://meta.appinn.net/t/100929) ⭐️ 8.0/10

巡影（Mediary Scout）2.0 将 115、夸克、UC、123、光鸭和天翼网盘接入片库，支持 AI 找片、追更与选源，并新增 Android 手机端、电视端及多架构 NAS 预构建镜像。macOS、Windows 端及 NAS 自托管的核心功能永久免费开源，多端云同步为可选付费服务。

telegram · appinnfeed · 1月1日 13:09

**「体验门槛」** 搜索需要自备或部署 PanSou 服务，软件不内置第三方资源站。

**标签**: `#新鲜软硬件`, `#开源工具`, `#私人影院`, `#多端支持`, `#AI找片`

---

<a id="item-taste-radar-11"></a>
### [Windfall 打通 M4 外接显卡](https://news.google.com/rss/articles/CBMi8gJBVV95cUxOMnZoVjNlNzRMR0NxTktoaVM4Q1VLRHRYeTY5TW4yRmRMUEctS0JhUEpZWmJxOVBRaG1INTVJY3ZMWGdUUFNRRWNRZ0JLaF9uOHkyZXBxM0pnaVBDS2J1MDZ4alhSRzZ0dlBVNjExbmYtakZrSGNzanJjSXRER3RCVUF0MmM1MnpOaTZsMGhlS2hXWkhWWEppcEVaMmFEOUdORHFrcXFFSEZnN3dBUE4yc19ibERBNGZNSllmTFVXVXh5aHE2VS1ubUxzSzA4NEV4UGVBR01ZeGhrOC00UWdVQ041WEJtRmdKUnVGa3pDMWtlUTdLM1hScGx4czBHbjh0SC1vTmVPSG5wSDhPX0Jnb3doNmZUdWJSZWJ3VmZRcUd3eDFLcGtIZXBNRFBZWGxqeVlTRzEtQVU1UzNJYzgtU1lvWWE0Y0prNDd1V0dEdFljSFNldFd3NDQ5VldwYXdvS2RWUmZCSVV0aVBHQVViazJR?oc=5) ⭐️ 8.0/10

Tom's Hardware 报道，开源 Windfall Metal 驱动支持 Apple M4 使用 NVIDIA 和 AMD GPU。演示用 MacBook Air M4 搭配 RTX PRO 6000 eGPU，在部分工作负载中可与 M5 Ultra Mac Studio 掰手腕；报道未说明具体兼容范围、接口要求和驱动成熟度。

google\_news · Tom's Hardware · 1月1日 14:40

**标签**: `#新鲜软硬件`, `#开源驱动`, `#Apple M4`, `#外接显卡`

---

<a id="item-taste-radar-12"></a>
### [react-bits 开源动画组件库走红](https://github.com/DavidHDev/react-bits) ⭐️ 7.8/10

DavidHDev/react-bits 是一套开源的 React/Next.js 动画与交互组件库，主打可定制，并明确面向人类开发者和 AI Agent。项目目前累计获得 56,505 颗 GitHub 星，单日新增 374 颗，可用于搭建更有表现力的网页产品与体验。

github · DavidHDev · 1月1日 20:12

**标签**: `#新鲜软硬件`, `#React组件库`, `#交互动画`, `#开源工具`

---

<a id="item-taste-radar-13"></a>
### [PurePixel 开源：PNG 脱敏不上传](https://www.v2ex.com/t/1269322#reply0) ⭐️ 7.8/10

PurePixel 是 SoloFlowOS 开源的浏览器端 PNG 脱敏工具，面向 AI 商业图交付：原图不上传，解码、扫描、像素处理、重编码和 ZIP 打包均在本机 Web Worker 完成，加载后可断网使用。它会重建仅含 IHDR、IDAT、IEND 的 PNG，并进行 CRC32 与逐像素回读核验；通用模式还以 RGB PSNR ≥ 42.5 dB、亮度 SSIM ≥ 0.995、单通道最大变化 ≤ 5/255 为画质护栏，不达标就降低强度或回退。源码、在线版和可复现基准仓均已公开；作者明确表示未验证 Google SynthID 清除效果，也不处理可见 Logo。

rss · V2EX 创造 \(独立新作品\) · 1月1日 13:17

**「看点与玩法」** 只想清理元数据并保持像素完全一致，可切换“纯像素复制”模式；想尝试减弱 LSB、DWT-DCT 等隐形水印信号，再使用通用模式。页面会给出处理前后的块级体检单，方便逐字节复核，适合有保密要求的设计、电商和 AI 交付团队；但商业发布仍须遵守各平台的 AI 内容标注规则。

**标签**: `#新鲜软硬件`, `#开源工具`, `#图片脱敏`, `#浏览器本地处理`, `#PNG安全`

---

<a id="item-taste-radar-14"></a>
### [Maglev 开源下载器：种子视频全包](https://github.com/Kaos599/Maglev) ⭐️ 7.6/10

Kaos599 开源的 Maglev 是一款免费 Android 下载工具，把种子客户端、下载管理器和视频下载器合进一个 App。它支持保存 YouTube、Instagram Reels 和 X 视频，提供链接暂停/续传、电影和剧集字幕自动获取、50+ 来源搜索及 RSS 自动下载；内置浏览器无广告，也无需账号。GitHub 页面显示该项目已有 2,268 星，今日新增 97 星。

github · Kaos599 · 1月1日 20:12

**标签**: `#新鲜软硬件`, `#开源工具`, `#Android`, `#下载器`

---

<a id="item-taste-radar-15"></a>
### [Unsloth：本地训练 LLM 与扩散模型](https://github.com/unslothai/unsloth) ⭐️ 7.5/10

Unsloth 是 GitHub 上的开源 Python 工具，主打在本地运行和训练 LLM 与扩散模型。它支持 GGUF、MLX，以及 Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等模型和生态；仓库目前累计 86,518 星，单日新增 244 星。

github · unslothai · 1月1日 20:12

**标签**: `#AI上新`, `#开源AI工具`, `#本地部署`, `#模型训练`

---

<a id="item-taste-radar-16"></a>
### [FounderOS 开源：一人公司 AI 指挥中心](https://github.com/Bennettxai/FounderOS) ⭐️ 7.5/10

Bennettxai 开源的 FounderOS，是专为“一人公司”打造的 AI 业务指挥中心：把沟通、获客漏斗、社交、财务、Agent 和知识图谱统一到一个实时仪表盘，由 AI 辅助管理各部门。项目采用 TypeScript 编写，GitHub 页面显示累计 3,463 Star，当天新增 195。

github · Bennettxai · 1月1日 20:12

**标签**: `#AI上新`, `#开源工具`, `#一人公司`, `#AI Agent`, `#TypeScript`

---

<a id="item-taste-radar-17"></a>
### [WorldMonitor 开源情报看板：API + MCP](https://github.com/koala73/worldmonitor) ⭐️ 7.5/10

koala73 在 GitHub 开源的 WorldMonitor，是一套用 TypeScript 构建的实时全球情报看板。它把地缘政治、冲突、航运咽喉、市场和各国风险集中到一处，同时提供 REST API 与 MCP 服务，既能直接看，也能接入其他应用或 Agent。仓库目前获得 96,741 颗星，单日新增 94 颗。

github · koala73 · 1月1日 20:12

**标签**: `#新鲜软硬件`, `#开源工具`, `#情报看板`, `#MCP服务`, `#TypeScript`

---

<a id="item-taste-radar-18"></a>
### [XPie 免费开源：X 创作者备份与互动插件](https://www.v2ex.com/t/1269355#reply0) ⭐️ 7.5/10

开发者 totoismi 推出 XPie（叉派），一款面向 X 创作者的免费开源浏览器插件，已于 2026 年 12 月 31 日上架 Chrome 和 Edge 扩展商店。它能一键保存帖子、长文、图片、GIF 和整串 Thread，下载视频并支持自动下载，还可同时保存原文与 X 提供的中英文译文。打开某位用户的帖子或主页，侧边栏会显示你给对方添加的备注、历史互动，以及你收藏过的对方帖子。

rss · V2EX 创造 \(独立新作品\) · 1月1日 19:32

**「本地优先设计」** 所有数据都在浏览器端处理，保存在用户指定的本地文件夹中，以普通 JSON 和媒体文件存储；无需注册，没有后端，不上传数据，也不统计用户行为，方便自行备份、迁移、二次开发或交给 AI Agent 处理。插件明确不做自动关注、点赞、转发和发帖；素材管理及内容创作功能尚未完成，作者表示后续会陆续完善。

**标签**: `#新鲜软硬件`, `#开源工具`, `#浏览器插件`, `#X平台`, `#本地优先`

---

<a id="item-taste-radar-19"></a>
### [Mearl 3.16：复用登录态直调接口](https://www.v2ex.com/t/1269341#reply0) ⭐️ 7.5/10

Mearl 3.16 是一款 Apache-2.0 开源的浏览器扩展与本地 CLI/MCP/Skill 运行时，可让 Claude Code、Codex、OpenCode 等 Agent 复用 Chrome/Edge 的真实登录态，直接调用站点接口。新版新增 OpenCLI 与 bb-browser 兼容层、免标签页请求、CSRF Cookie 自动注入及后台 Cookie 保活；遇到强前端签名或必须交互的页面才回退到标签页。可通过 \`npx @mearl/setup\` 安装，项目地址：https://github.com/mearlhq/mearl

rss · V2EX 创造 \(独立新作品\) · 1月1日 15:22

**「看点与玩法」** 对 JSON 接口清晰的站点，它走“接口优先”：请求在浏览器进程内发出、自动携带真实 Cookie，并按域名显式授权；只有强前端签名或必须交互时才开标签页。作者称，本地测试的 1,261 个非下载类 OpenCLI 适配器 100% 正常加载。定时保活可按设定间隔后台续期，遇到 401/403 或 302 登录跳转会暂停并在工具箱标黄，点“去登录”即可恢复。

**标签**: `#AI上新`, `#开源工具`, `#Agent浏览器`, `#登录态复用`, `#OpenCLI兼容`

---

<a id="item-taste-radar-20"></a>
### [可裁剪 Vue 后台与 7.4KB 埋点 SDK 开源](https://www.v2ex.com/t/1269325#reply1) ⭐️ 7.5/10

作者一次开源两套 MIT 项目：基于 Vue 3.5 的企业后台 mugsun-pc，以及自托管浏览器埋点 SDK @mugsun/track-web，均无闭源加密包或商业授权墙。后台的 AI 智能中心、二三维 GIS 和埋点分析看板采用“构建期裁剪 + 运行期探测”，作者称关闭模块即可零残留打包，CI 将入口压在 260 KiB gzip 内。SDK 核心作者实测为 7.40 KB gzip，回放子入口仅 5.52 KB，命中远端开关才懒加载 rrweb。在线只读演示可用访客账号 \`demo\`、密码 \`MugsunDemo2026\!\` 体验 AI 编排、二三维地图和会话回放；\[后台源码\]\(https://github.com/mugsun/mugsun-pc\)、\[SDK 源码\]\(https://github.com/mugsun/mugsun-track\)和\[文档\]\(https://mugsun.com/pc/\)均已公开。

rss · V2EX 创造 \(独立新作品\) · 1月1日 13:50

**「看点与玩法」** 这套设计把“大功能按需加”做成了工程约束：权限菜单由后端实时下发，退出登录或切换租户时会清空动态路由、字典缓存和内存态 SM4-GCM 会话密钥。监控侧默认清洗密码框、验证码、银行卡及 URL 令牌，支持 IndexedDB 离线重传，并用 44 KB sendBeacon 额度保护避免页面卸载时阻塞主通道，适合自建前端监控与录屏回放。

**标签**: `#新鲜软硬件`, `#开源工具`, `#Vue 3`, `#前端埋点`, `#模块化架构`

---

<a id="item-taste-radar-21"></a>
### [Pocock 的 Agent 技能库登日榜](https://github.com/mattpocock/skills) ⭐️ 7.0/10

Matt Pocock 把自己的 \`.agents\` 目录整理成 GitHub 仓库 \`mattpocock/skills\`，定位很直接：给真正工程师用的 Agent Skills。仓库主要使用 Shell；据 GitHub 日榜数据，累计获得 364,564 个 Star，今日新增 1,052 个，并登上日榜。

github · mattpocock · 1月1日 20:12

**标签**: `#AI上新`, `#Agent技能`, `#开源工具`, `#GitHub热门`

---

<a id="item-taste-radar-22"></a>
### [llmfit：一条命令筛出本机能跑的模型](https://github.com/AlexsJones/llmfit) ⭐️ 7.0/10

AlexsJones 在 GitHub 推出开源 Rust 工具 llmfit，主打“一条命令找出你的硬件能跑哪些模型”。它覆盖数百个模型与提供商，适合在本机部署前快速筛选可用方案。项目已累计获得 42,403 星，GitHub 日榜显示当日新增 37 星。

github · AlexsJones · 1月1日 20:12

**标签**: `#AI上新`, `#开源工具`, `#模型适配`, `#Rust`

---

<a id="item-taste-radar-23"></a>
### [The Georgia 字体限免：$15→0](https://free.apprcn.com/limited-time-get-the-georgia-for-free/) ⭐️ 7.0/10

The Georgia 是一款英文花体字，原价 15 美元，现限时免费，支持 Windows 和 macOS，可用于商业及非商业场景。限免截至 2027 年 1 月 2 日 14 时，可通过 \[Creative Fabrica 每日赠品页\]\(https://www.creativefabrica.com/daily-gifts/ref/2025266/\) 领取，也可从 \[夸克网盘\]\(https://pan.quark.cn/s/d957bb4b879e\) 获取。

rss · 反斗限免 \(正版限免与羊毛\) · 1月1日 17:03

**标签**: `#福利羊毛`, `#字体限免`, `#商业可用`, `#Windows与macOS`

---

<a id="item-taste-radar-24"></a>
### [HT Work Focus 限时免费领取](https://free.apprcn.com/ht-work-focus-8/) ⭐️ 7.0/10

Windows 效率工具 HT Work Focus 正在限免，原价 29.94 美元，现在可免费获取。它能限制社交网络、聊天、游戏、网站和应用程序，并跟踪、管理团队电脑活动。领取截至 2027 年 1 月 2 日 16 时，可通过 Giveaway of the Day 页面获取，页面另附夸克网盘地址。

rss · 反斗限免 \(正版限免与羊毛\) · 1月1日 16:59

**标签**: `#福利羊毛`, `#Windows限免`, `#效率工具`, `#团队管理`

---

<a id="item-taste-radar-25"></a>
### [苹果新年大促：Mac 最高直降 300 美元](https://www.macrumors.com/2027/01/01/apples-new-year-blowout/) ⭐️ 7.0/10

亚马逊上，Apple Watch Series 12 两款 GPS 版均降 100 美元，42mm 为 299 美元、46mm 为 349 美元；M5 MacBook Air 13/15 英寸（16GB/512GB）均降 300 美元，分别为 999 和 1,199 美元。Mac mini 三款配置均降 199 美元，M6 16GB/512GB 为 899.99 美元，M5 Pro 24GB/512GB 为 1,499.99 美元；M5 Max Mac Studio 36GB/512GB 降 299 美元至 2,199.99 美元。Best Buy 的 \(RED\) AirPods Max 2 也降 100 美元至 449 美元，原文未写明活动截止日期。

rss · MacRumors · 1月1日 16:59

**「看点与玩法」** 这轮 Mac mini、Mac Studio 不只是追平假日低价：原文称部分价格比此前追踪的假日纪录最多再低 99 美元。M6 Mac mini 24GB/512GB 同样降 199 美元至 1,099.99 美元；M5 MacBook Air 则在亚马逊持平假日史低价，13 英寸 999 美元起。

**标签**: `#福利羊毛`, `#苹果折扣`, `#Mac mini`, `#Apple Watch`

---

<a id="item-taste-radar-26"></a>
### [特斯拉 Robotaxi 车顶内置星链](https://news.google.com/rss/articles/CBMie0FVX3lxTFAweFNaTF9zYW5oTVhmWDU2cUx2SHdOU1BOYWhNRzhtQ1RDQWU5ZG9VbnNXSXRjYzJJWC0yYUtaTmRpZ2xQdFB0SWM1TWxMZ0IycnNpRnJSWXhTaXJ4TXg3UEN3RktiNXphWllQSzFQSkRkUHhOMlNVOW9yNA?oc=5) ⭐️ 6.5/10

Motor1 报道称，特斯拉 Robotaxi 已把 Starlink 集成进车顶，看点就在车顶内置的卫星连接方案。具体模块形态、覆盖范围、量产状态和使用资费，仍需等官方细节。

google\_news · Motor1.com · 1月1日 15:25

**「看点与玩法」** 此前有报道称，特斯拉车主可用 74 美元购买 Starlink Mini 便携网络设备；这次则强调 Robotaxi 车顶内置方案，区别在于独立便携设备与车身集成。74 美元为历史优惠信息，活动资格、截止时间和库存需核实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.google.com/rss/articles/CBMixwFBVV95cUxOUVkzVkVVSXNFWUw2VW9qMlJDcDA0TnhObHBJMjR6RXBLYXM1VjZWN092dHVFbXlSMnRkRTktSW95NU9mQ1h1VHRxYzBrc2ZUVy00WFJ4LUFLai1DRmI4dE9oeUtGT1gwQ2RsRkotekxyVnFlQnhpMVF5eUt6YkdXRkdvZzVtbVd3T1lWc0FYZ3p3Z2VNRTl4M18yVFFaamxXVjMwcWEzTE8zRzZWWGs5bDBNN0MzNDR1ZWszNTc0aVJuUkJ0UUJv?oc=5">2026-12-31 — 特斯拉车主 74 美元入手星链 Mini</a></li>

</ul>
</details>

**标签**: `#大厂动作`, `#Tesla`, `#Robotaxi`, `#Starlink`, `#车载卫星网络`

---

## B 圈热点雷达

<a id="item-crypto-radar-1"></a>
### [Relay 协议疑遭攻击，损失约 1090 万美元](https://www.panewslab.com/zh/articles/01a2d123-02af-7602-a578-35c0a32c88a5) ⭐️ 9.0/10

1 月 1 日，据 PeckShieldAlert 监测，Relay Protocol 在 EVM 链上遭攻击，损失约 1090 万美元；被盗资金已兑换为 6662.8 枚 ETH，价值 1077 万美元，分别存放于 0xE3E665..C7E4d 和 0xe8d5F0...311A6。ZachXBT 的社区警报则称事件为“疑似攻击”并涉及多个 EVM 链，攻击原因、最终损失及后续处置仍待确认。

rss · PANews \(Web3深度快讯\) · 1月1日 12:04

**「盘面与逻辑」** 目前已知资金已兑换为 ETH 并分存两个地址，现有来源未显示其已抛售；是否形成 ETH 抛压取决于后续是否转入交易所或继续转移。千万美元级安全事件可能压制 Relay 及跨链桥赛道风险偏好，但现有来源未提供漏洞原因、赔付或追回进展。

**标签**: `#B圈热点`, `#安全事件`, `#ETH`, `#链上攻击`

---

<a id="item-crypto-radar-2"></a>
### [Relay 被盗约 1090 万美元，撤销闲置授权](https://www.techflowpost.com/newsletter/152020/revoke-cash-advises-users-to-revoke-unneeded-relay-token-approvals) ⭐️ 9.0/10

1 月 1 日，Revoke.cash 称跨链桥协议 Relay 遭黑客攻击，损失约 1090 万美元。其经链上核查表示，被盗资金来自 Relay 自身存款合约（Depository）和 Solver 钱包；检查 44 条链后，暂未发现攻击者利用 Relay 代币授权从用户钱包转走资产，也无证据表明事件涉及代币授权漏洞。Relay 称用户无需操作，但 Revoke.cash 仍建议撤销不再需要的 Relay 代币授权，后续需要时可重新授权。

rss · 深潮 TechFlow · 1月1日 14:00

**「盘面与逻辑」** 现有核查将损失来源指向 Relay 自身资金，暂无用户授权被盗证据；但“未发现”不等于风险已完全排除，闲置授权仍可按建议撤销。

**标签**: `#B圈热点`, `#安全事件`, `#Relay`, `#钱包授权`

---

<a id="item-crypto-radar-3"></a>
### [Relay 被指密钥复用，损失约 1090 万美元](https://m.theblockbeats.info/flash/385724?from=telegram) ⭐️ 9.0/10

前 NEAR 核心开发者 Vadim 称，Relay 在以太坊、Arbitrum 和 Optimism 上的多个合约共用同一提款密钥，攻击者利用异常签名订单绕过正常存款流程，损失约 1090 万美元。其披露称，攻击者先以 1 美元测试，随后诱使存款合约每次将约 30 枚 ETH 转回合约地址；208 次异常转账被记为攻击者存款，Solver 钱包再据此付款。Vadim 还称，该权限风险曾在 2026 年 7 月通过公开 Issue 报告，却被以“Not a bug”关闭；上述机制与报告说法均来自其披露，Relay 尚未说明相关签名订单如何泄露。

telegram · theblockbeats · 1月1日 15:06

**「盘面与逻辑」** 若披露属实，单一提款密钥跨三条链复用，可能使签名风险同时波及多个链上合约，也暴露出合约对自有资金与用户存款识别不足。攻击根因、签名订单来源及此前 Issue 处理过程仍待 Relay 或独立调查验证。

**标签**: `#B圈热点`, `#安全事件`, `#DeFi`, `#跨链风险`

---

<a id="item-crypto-radar-4"></a>
### [Relay 确认遭攻击，暂停全部支持链](https://foresightnews.pro/news/h5Detail/121394) ⭐️ 9.0/10

1 月 1 日，Relay Protocol 发文确认遭遇攻击，已暂停所有支持链上的 Relay 服务并采取额外预防措施；团队正在调查和评估影响，暂未确定恢复时间。团队称用户资金不存在风险；此前链上侦探 ZachXBT 称事件涉及多个 EVM 链，初步估算损失约 1090 万美元，但该金额尚未获官方确认。

telegram · ForesightNews · 1月1日 09:46

**「盘面与逻辑」** 全部支持链停服将暂时中断相关跨链服务，并可能压制跨链桥赛道信心；攻击路径、实际损失和恢复时间仍待披露，团队所称“用户资金无风险”尚不能替代独立核验。

**标签**: `#B圈热点`, `#安全事件`, `#跨链桥`, `#Relay Protocol`

---

<a id="item-crypto-radar-5"></a>
### [Relay 遭攻击，损失约 1090 万美元](https://foresightnews.pro/news/h5Detail/121398) ⭐️ 9.0/10

据前 NEAR 核心开发者 Vadim 分析，Relay Protocol 遭攻击，损失约 1090 万美元。攻击前合约仅持有 53 枚 ETH，却在数分钟内记录约 6200 枚 ETH 新增存款；攻击者利用 Relay 认可的密钥签署指令，将合约自身 ETH 反复转回合约，共执行 208 次、每次约 30 枚。合约误将这些自转账记为攻击者存款，Relay 钱包随后依据虚假记录向其支付跨链资产。

telegram · ForesightNews · 1月1日 14:40

**「盘面与逻辑」** 该事件凸显跨链协议在授权密钥和入金识别上的安全风险：若攻击路径获进一步确认，合约自转账被误记为用户存款可能是损失放大的关键。当前细节来自第三方分析，仍需项目方说明或链上证据进一步验证。

**标签**: `#B圈热点`, `#安全事件`, `#跨链协议`, `#Relay`

---

<a id="item-crypto-radar-6"></a>
### [Strategy 净买入 182,503 枚 BTC](https://www.panewslab.com/zh/articles/01a2d176-a6e8-7492-baaa-0b08feb868c6) ⭐️ 8.0/10

PANews 1 月 1 日消息，据 Bitcoin Treasuries 监测，Strategy 在 2026 年净买入 182,503 枚 BTC，持仓量增长超过 27%。报道同时称，该买入量超过 2026 年全年开采的 BTC 总量，但未披露交易明细、买入均价或资金来源。

rss · PANews \(Web3深度快讯\) · 1月1日 13:35

**「盘面与逻辑」** 若监测口径准确，Strategy 的年度净买入规模高于同期新增开采量，将强化 BTC 机构需求叙事。但缺少买入节奏、均价及资金来源，不能仅凭该数据判断后续买盘持续性或价格影响。

**标签**: `#B圈热点`, `#BTC`, `#Strategy`, `#机构增持`

---

<a id="item-crypto-radar-7"></a>
### [BTC、ETH 年度重挫，数字人民币地位入法](https://www.panewslab.com/zh/articles/01a2d07b-9136-7303-8b1f-a5bdc4c0298f) ⭐️ 8.0/10

CoinGlass 数据显示，2026 年 BTC、ETH 全年回报率分别为-43.64%和-46.15%，分别录得历史第四差和第三差年度表现。据检察日报报道，2026 年 12 月 31 日，十四届全国人大常委会第二十六次会议表决通过修改中国人民银行法的决定；新法明确数字人民币法律地位，自 2027 年 4 月 1 日起施行。

rss · PANews \(Web3深度快讯\) · 1月1日 09:05

**「盘面与逻辑」** BTC、ETH 年度深跌，叠加 Coinbase 比特币溢价连续 100 日为负，显示市场仍处承压状态；但该溢价仅反映平台价差，不能单独证明机构资金外流。数字人民币法律地位明确属于监管框架完善，不宜直接视作 BTC、ETH 等加密资产的利好。

**标签**: `#B圈热点`, `#监管政策`, `#安全事件`, `#BTC`, `#ETH`

---

<a id="item-crypto-radar-8"></a>
### [早期矿工转移 1.54 万枚 BTC](https://www.odaily.news/zh-CN/newsflash/553133) ⭐️ 8.0/10

一位比特币早期矿工自 12 月 2 日起累计转移 1.54 万枚 BTC，报道估值约 7.14 亿美元，资金来自 2009 年和 2010 年的区块奖励。Galaxy Research 预计其最终可能转移 2.1 万至 2.3 万枚 BTC；其中 16 个奖励于 12 月 3 日转出 800 枚，休眠近 17 年。

rss · Odaily 星球日报 · 1月1日 18:02

**「盘面与逻辑」** 远古地址异动可能强化“巨鲸苏醒”担忧，但 Kairos Research 统计的约 4.3079 万枚休眠至少七年的 BTC 中，仅 9.7%进入已知交易所钱包，尚不足以确认抛售。后续应关注交易所流入及转移是否继续，避免将链上移动直接等同于卖压。

**标签**: `#B圈热点`, `#BTC`, `#链上异动`, `#巨鲸动向`

---

<a id="item-crypto-radar-9"></a>
### [币安据报迁移 34.05 万枚 BTC 至更安全地址](https://www.odaily.news/zh-CN/newsflash/553117) ⭐️ 8.0/10

据 Odaily 转引 Decrypt，币安据报将约 34.05 万枚 BTC 转入“更安全地址”，估值约 150 亿美元；原文未提供交易哈希或具体地址，迁移细节仍待链上核验。报道援引谷歌量子研究团队估算称，13 台量子计算机协同约 21 秒可破解一个比特币密钥，但目前尚无机器具备该能力，Bitcoin Security Consortium 称多数专家预计此类机器在 2030 年代前不会出现。Coinbase、Ripple 等 80 多家加密公司已于 12 月 9 日承诺公布量子防御计划；Glassnode 称截至 12 月 28 日约 544 万枚 BTC、占供应量 27%，位于公钥已公开的地址。

rss · Odaily 星球日报 · 1月1日 16:01

**「盘面与逻辑」** 大额迁移可能强化量子安全叙事，但并不等同于比特币已被破解；报道未给出交易哈希，也未证明迁移与量子风险存在直接因果。需警惕将公钥暴露等同于资产即将被盗，或把交易所地址迁移直接解读为抛压。

**标签**: `#B圈热点`, `#BTC`, `#量子安全`, `#交易所动态`, `#链上异动`

---

<a id="item-crypto-radar-10"></a>
### [美国现货比特币 ETF 首次年度净流出 73 亿美元](https://cointelegraph.com/news/bitcoin-etfs-2026-first-year-net-sales?utm_source=rss_feed&amp;utm_medium=rss&amp;utm_campaign=rss_partner_inbound) ⭐️ 8.0/10

2026 年，美国现货比特币 ETF 录得首次年度净流出，规模达 73 亿美元。年末最后一周虽净流入 1.559 亿美元，但比特币全年价格跌幅超过 43%。

rss · Cointelegraph · 1月1日 13:33

**「盘面与逻辑」** 全年净流出与 BTC 跌超 43%显示 ETF 资金与价格同步承压。最后一周虽转为净流入，但单周数据不足以确认资金面反转，且该消息未提供新的明确催化。

**标签**: `#B圈热点`, `#BTC`, `#ETF`, `#资金流向`

---

<a id="item-crypto-radar-11"></a>
### [美国称查扣近 4.75 亿美元伊朗加密资产](https://m.theblockbeats.info/flash/385718?from=telegram) ⭐️ 8.0/10

据 BlockBeats 1 月 1 日转述，美国中央司令部前一日公告称，2026 年内已联合美国政府部门及商业机构，查扣近 4.75 亿美元与伊朗有关的加密资产；其中 3.5 亿美元于报道所称的“去年 10 月”冻结，过去两个月又追加查扣 1.25 亿美元。CENTCOM 称，相关资产与伊朗中央银行有关，行动旨在切断相关资金支持境外武装组织及恐怖活动的渠道。报道还称，这笔资金将分配给 1300 多名美国军人、文职承包商及阵亡军人家属，用于履行美国联邦法院在五起合并诉讼中的赔偿判决。

telegram · theblockbeats · 1月1日 13:37

**「盘面与逻辑」** 若获官方材料确认，此事将强化涉恐融资及主权实体相关加密资产遭冻结、查扣和用于法院判决赔偿的风险预期；报道未披露具体币种、链或地址，暂难判断对单一资产的直接影响。Horizon 历史摘要另称，伊朗内阁 12 月 30 日将加密兑换交易独占监管权授予伊朗央行，但这只是背景，不能验证本次查扣，当前报道的时间线仍待核验。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.panewslab.com/zh/articles/01a2c9a0-ca1f-7575-bb31-36fb1dc545f6">2026-12-31 — 伊朗央行获加密交易独占监管权，交易所须持牌</a></li>

</ul>
</details>

**标签**: `#B圈热点`, `#监管执法`, `#地缘政治`, `#伊朗`

---
{% endraw %}

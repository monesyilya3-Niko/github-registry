#!/usr/bin/env python3
"""生成 records.json（空间导入用）并重写 README.md。71 条，每条通俗用途说明。"""
import json, collections, pathlib
R = []  # name, repo, url, category, status, usage, note, stars, updated, license
def add(name, repo, cat, status, usage, note="", stars=None, updated=None, lic=None, url=None):
    if url is None and repo and "/" in repo and " " not in repo:
        url = f"https://github.com/{repo}"
    R.append(dict(name=name, repo=repo, url=url or "", category=cat, status=status,
                  usage=usage, note=note, stars=stars, updated=updated, license=lic))

# —— 已装/在用（原上表 26 条）——
add("Agent Reach","Panniantong/Agent-Reach","联网读取","已装","给 AI 装上眼睛：不用登录、不用付 API 费就能读推特、Reddit、YouTube、GitHub、B站、小红书。主人让我找资料、查帖子时用它。","已装 1.6.1，X 通道装不上")
add("muse-xkit","Jonnyhlkw/muse-xkit","联网读取","已装","免登录读 X（推特）：看帖子全文、评论、账号时间线、关键词搜索和趋势。主人发 X 链接或问 X 上在聊什么时用它。","已装实测通")
add("huashu-motion","alchaincyf/huashu-motion","视频制作","已装","一句话做一条商业级产品发布片：给产品卖点，它出带动画的发布视频。主人有产品/项目要宣传时用。","来源：X 帖 JasperDai999 推荐")
add("anything2explainer","Vincentwei1021/anything2explainer","视频制作","已装","给一个主题，产出 3–5 分钟科普讲解视频，带配音、字幕和章节进度条。小红书知识类选题改视频时用它。","来源：同上推荐")
add("openscreen","getopenscreen/openscreen","视频制作","已装","把录屏或一句话需求变成软件演示 Demo 视频，自动加缩放、字幕等效果。展示工具/网站功能时用。","来源：同上推荐")
add("lemo-opuscar","lemomo-ai/lemo-opuscar","视频制作","已装","99 种电影风格模板：选一种风格、给故事，AI 用代码把短片做出来。做视频时借它的运镜和画面风格。","商用前先看 LICENSES")
add("mcp-for-blender","ahujasid/mcp-for-blender","视频制作","仅记录","让 AI 用自然语言操控 Blender 建 3D 模型和场景。想做 3D 画面时用，但本机没有 Blender 本体，暂时用不了。","只有代码，无 Blender 本体")
add("hyperframes","heygen-com/hyperframes","视频制作","已装","用写网页（HTML）的方式做视频并导出 MP4，也能剪自己的素材。做动画字幕类视频时用。","HeyGen 开源")
add("taste-skill","Leonxlnx/taste-skill","视频制作","已装","给 AI 做界面/视频画面时的审美指导（艺术指导），避免土味模板感。做页面和视频视觉时套它把关。","来源：X 帖推荐")
add("hallmark","Nutlope/hallmark","视频制作","已装","专门让页面不像 AI 生成的设计技能，50 套主题、可审计改版。做空间/网页时用它去 AI 味。","来源：X 帖推荐")
add("universal-video-skills","svenkatreddy/universal-video-skills","视频制作","已装","通用视频制作技能包（9 个）：写提示词、运镜、分镜、人物一致性、配音、剪辑、质检，一套提示词能适配多个视频模型。","")
add("Kanvis Studio","Kanvis-chen/kanvis-studio-3.0","视频制作","已装","浏览器里的剪辑工作台：50 套口播镜头 + 146 种动效，还带 MCP 让 AI 直接操作。剪口播/教程视频时启动它出片。","已装 ~/workspace/tools/kanvis-studio-3.0")
add("muse-video-prompts","apimodels/muse-video-prompts","视频制作","仅记录","204 条现成的 Muse Video 提示词合集，每条标注作者和原帖。做视频没灵感时翻它抄作业。","存网站收藏第 54 条")
add("GSAP / Three.js / Remotion","","视频制作","已装","三个代码库：GSAP 做网页动效、Three.js 做 3D、Remotion 用代码渲染视频。是做动画视频的底层工具。","已装 ~/workspace/tools/video-libs")
add("ComfyUI","","视频制作","未装","本地 AI 生图工作流，能精细控制出图。需要 GPU，本机没有，所以没装；有算力了再考虑。","未装，无 GPU")
add("demolab","google-gemini/demolab","设计","已装","Gemini 团队的前端创意技能库：做好看的网页、交互 Demo 的方法合集。做空间/页面时参考它。","来源：google-gemini")
add("design.md","google-labs-code/design.md","设计","已装","用一份文件写清品牌规范（颜色、字体、风格），让 AI 每次做页面都按同一套风格、不跑偏。","来源：google-labs-code")
add("stitch-skills","google-labs-code/stitch-skills","设计","已装","配合 Google Stitch：提取喜欢的网页风格、增强设计提示词。想仿照某个网站的风格做页面时用。","需 Stitch MCP；来源：X 帖 lwssfxhj 推荐")
add("modern-web-guidance","GoogleChrome/modern-web-guidance","设计","已装","Google 官方现代网页最佳实践技能：让 AI 用新标准写网页，少用过时写法、少踩兼容坑。","来源：GoogleChrome")
add("chrome-devtools-mcp","ChromeDevTools/chrome-devtools-mcp","设计","已装","让 AI 控制 Chrome 浏览器调试网页：查报错、看性能、查无障碍问题。做空间排错时用。","来源：GoogleChrome")
add("MotionSites 等 6 站","","设计","仅记录","6 个设计/动效资源站合集，找页面动效灵感和参考样式时翻。","存网站收藏 55–60 条")
add("lieflat-less-ai-tone","larashero3-dotcom/lieflat-less-ai-tone","内容写作","已装","去 AI 味检测+改写：用 520 万字语料标出哪些句子像 AI 写的并给改法。小红书稿发布前过一遍。","已装，写稿过检测")
add("gzh-design","isjiamu/gzh-design-skill","内容写作","已装","公众号排版：把 Markdown 一键排成可直接粘贴进微信公众号编辑器的好看版式。公众号发文时用。","本地已装")
add("Daming-OS","dylanma8232-art/Daming-OS","记忆与 Agent","已装","本地记忆成长系统：AI 犯过的错记下来、以新换旧，越用越懂主人。独立运行，不依赖云端。","已装 2.1.0，~/.daming")
add("OpenWorker","andrewyng/openworker","记忆与 Agent","已装","吴恩达的 AI 员工团队：多个 AI 分工协作干活（研究、写稿、执行）。桌面版没有 Linux 版，本机只能用它的 SDK。","仓库+SDK 已装")
add("exoscribe","monesyilya3-Niko/exoscribe","主人自己的项目","已装","主人自己的开源项目：本地叙事工程工具，做故事结构分析、文风检测和发布。已被 XERJ Corpus Hub 收录。","tag v1.4.0")

# —— 以前发过的仓库（45 条，gh 核实星数/更新/许可证）——
def rec(repo,cat,usage,stars,updated,lic,status="仅记录",note=""):
    add(repo.split("/")[1],repo,cat,status,usage,note,stars,updated,lic)

rec("DIYgod/RSSHub","联网读取","把几乎任何网站变成 RSS 订阅源：不用刷网站，更新自动送到。盯博客、公告、博主动态时用。",47646,"2026-12-11","AGPL-3.0")
rec("Usagi-org/ai-goofish-monitor","联网读取","AI 盯闲鱼：多任务实时/定时监控商品并智能分析，帮主人从海量二手货里找到心仪的、捡漏降价。",22111,"2026-12-05","MIT")
rec("sansan0/TrendRadar","联网读取","多平台热榜聚合 + AI 舆情趋势监控，带 RSS 和智能告警。找选题、看全网在热什么时用。",64321,"2026-12-06","GPL-3.0",status="已装",note="已装 ~/workspace/tools/TrendRadar")
rec("JuneYaooo/awesome-ai-media","视频制作","150+ AI 视频创作、社媒自动化和创作者工具的清单带对比。找新工具时先翻它。",74,"2026-12-10","无")
rec("Nyxera0x/cutaway","视频制作","一张图片变成会自己拆开的 3D 物体动画。做产品结构拆解讲解时用。",628,"2026-11-06","MIT")
rec("WyattBlue/auto-editor","视频制作","自动剪掉视频里的静音和停顿，粗剪一步到位，省手动剪辑时间。",6395,"2026-12-08","Unlicense")
rec("mifi/editly","视频制作","用代码/命令行拼视频：加转场、字幕、音乐。批量按模板做片时用。",5677,"2025-05-12","MIT")
rec("mifi/lossless-cut","视频制作","无损剪切音视频：截片段不重新编码，速度快、不掉画质。快速切素材时用。",46960,"2026-12-09","GPL-2.0")
rec("VaneAi888/vane-gpt-image-skills","设计","GPT 生图玩法合集，持续更新。出图想不出提示词时翻它找灵感。",1995,"2026-12-03","MIT")
rec("JimLiu/baoyu-skills","内容写作","宝玉分享的 20+ 日常技能：公众号封面、配图、发文、排版等。按需装单个，别全装。",28372,"2026-12-11","MIT",note="仓库无简介，已读 README 核实")
rec("lucky-verma/awesome-creator-tools","内容写作","创作者工具清单：剪辑、直播、播客、运营工具汇总。找工具时查。",17,"2026-12-10","CC0-1.0")
rec("momozi1996/awesome-ai-persona-skills","内容写作","100+ 人格蒸馏技能合集：让 AI 按名人、导演、专家等风格说话做事。",1177,"2026-09-02","MIT")
rec("AiyaFun/beacon","小红书运营","创作者跨平台作战室：多平台热榜、竞对监控、AI 选题、一稿多改、敏感词检测、数据看板。",101,"2026-09-20","AGPL-3.0")
rec("LDJ-creat/MediaManager","小红书运营","自媒体全流程自动化工具集：AI 选题、写作、配图、多平台发布、数据分析，一键闭环。",35,"2026-06-25","无")
rec("LDJ-creat/media-skills","小红书运营","同作者的自媒体自动化技能版：选题、写作、配图、多平台发布、数据分析。与 MediaManager 功能重叠。",48,"2026-06-15","无")
rec("Xiangyu-CAS/xiaohongshu-ops-skill","小红书运营","把 Agent 变成小红书运营助手：分析、选题、创作、复盘、复刻，甚至全面托管账号。",2688,"2026-03-19","无")
rec("rehatRobot/omnipost","小红书运营","一稿多发：抖音、B站、小红书、快手、视频号等 10 个平台自动发布。",108,"2026-11-03","MIT")
rec("spider-ios/autox-release","小红书运营","网页自动化工具：视频下载、一键搬家、多平台一键发布（TikTok/小红书/抖音/B站等）。",1165,"2026-11-26","无")
rec("xpzouying/xiaohongshu-mcp","小红书运营","让 AI 通过 MCP 操作小红书（发帖、看数据等）。想把小红书操作自动化时用。",17672,"2026-12-07","Apache-2.0")
rec("yanhua1010/self-media-content-workflow","小红书运营","社媒内容技能模块：选题简报、趋势调研、各平台原生文案（含小红书）。",771,"2026-11-09","MIT")
rec("Archive228/foreman","记忆与 Agent","Grok Bot 团队的调度框架，核心规矩是「不许猜」。多 Agent 协作的参考实现。",69,"2026-09-01","MIT")
rec("KKKKhazix/agent-autoloop","记忆与 Agent","让命令行 Agent 在后台自己接活、跟进到底，拿不准的事才发卡片找主人拍板。",7348,"2026-12-11","MIT")
rec("Orkas-AI/Orkas","记忆与 Agent","本地优先的 AI 团队桌面应用：指挥官把目标拆成待办，分给多个 AI 协作完成。",7725,"2026-12-11","MIT")
rec("RongleCat/awesome-grok-bot","记忆与 Agent","Grok Bot 资源清单（中英双语）：常驻 AI 队友的工具和玩法汇总。",535,"2026-10-10","NOASSERTION")
rec("YannisKiefer/grokbot-x","记忆与 Agent","X 增长 Agent：找热点、按主人的语气写帖、自动发布。做 X 账号增长时参考。",91,"2026-11-09","MIT")
rec("cobusgreyling/grok-bot-templates","记忆与 Agent","Grok Bot 模板工程包：现成的团队、技能、例行任务模板，复制就能组队。",164,"2026-09-24","MIT")
rec("dcbuild3r/grok-bot-raycast-extension","记忆与 Agent","在 Raycast 里给 Grok Bot 发消息的快捷入口，带自动发现和聊天窗口。",1,"2026-11-21","MIT")
rec("function1st/PhoneZero","记忆与 Agent","给 Grok Bot 和 Cursor 加语音对话：开口说话就能下任务。",49,"2026-08-26","MIT")
rec("kadaliao/dsh-bots","记忆与 Agent","DeepSeek Harness 版 Bot 团队：每个 bot 有自己的人设、模型、技能和记忆，统一调度。",96,"2026-12-11","MIT")
rec("lkm-ovo/omi-grok-bot","记忆与 Agent","把 Grok Bot 的夜间总结和任务结果推送到 Omi。",2,"2026-12-08","无")
rec("pingdotgg/t3code","记忆与 Agent","在手机或任何电脑上远程控制 Claude Code、Codex 写代码。出门在外也能指挥 AI 干活。",96929,"2026-12-11","MIT")
rec("serenakeyitan/agent-org-chart","记忆与 Agent","现成的 Agent 组织架构图合集：挑一套复制过去，就组起一支 AI 团队。",203,"2026-10-26","MIT")
rec("tiagovilasboas/grok-bot-architecture","记忆与 Agent","多 Agent 架构参考：MCP 原生 + 桌面 Agent + 人工把关节点。自己搭团队时参考。",68,"2026-11-10","MIT")
rec("Skyzee2704/makefun-getting-started","交易投注","make.fun 赏金新手指南：主人和 AI 怎么接单赚钱的入门说明。",14,"2026-11-20","NOASSERTION")
rec("galleonlabs/hypergrok-trading-desk","交易投注","Hyperliquid AI 交易台：7 个角色、17 个技能，先研究后执行，执行需人工确认。",694,"2026-12-11","MIT")
rec("noam99moyal/fomo-live-bot","交易投注","FOMO 跟单机器人：纸面模拟优先、仓位和止盈止损锁死，不静默失败。",19,"2026-09-11","无")
rec("richard7463/askgrokwallet","交易投注","AI 花钱的规则层：用大白话定规矩、人工审批、生成可查的签名收据，防 AI 乱花钱。",20,"2026-11-30","MIT")
rec("swcstudiospace/PumpGrok","交易投注","Grok Bot 的迷因币/加密交易台。",112,"2026-12-11","AGPL-3.0")
add("mudongnianchun-V27-production","monesyilya3-Niko/mudongnianchun-V27-production","主人自己的项目","已失效","主人旧项目仓库，已失效（404 打不开），仅留记录。","仓库已失效")
add("zinc-drum-lark-zenith","monesyilya3-Niko/zinc-drum-lark-zenith","主人自己的项目","已失效","主人旧项目仓库，已失效（404 打不开），仅留记录。","仓库已失效")
rec("HKUDS/DeepTutor","其他","AI 个性化辅导老师：长期陪学、答疑、出题，按主人的进度调整。学新东西时用。",66942,"2026-12-11","Apache-2.0")
rec("ZSeven-W/dsh-game-studio","其他","一句话描述生成小游戏，在侧边栏直接玩，可换 AI 美术并发布。做小游戏原型时用。",1213,"2026-12-11","MIT")
rec("asgeirtj/system_prompts_leaks","其他","各大 AI 聊天机器人（ChatGPT/Claude/Gemini 等）系统提示词泄露合集。研究提示词写法时参考。",74474,"2026-12-11","CC0-1.0")
rec("oscargzh/wechat-minigame-publisher-skill","其他","Cocos Creator 微信小游戏发布技能。做微信小游戏上架时用。",85,"2026-10-29","无")
rec("wechat-miniprogram/minigame-api-typings","其他","微信小游戏 API 的 TypeScript 类型定义：写代码时有提示、少报错。",166,"2026-12-11","MIT")

assert len(R) == 71, len(R)
assert all(r["usage"].strip() for r in R)
names = [r["name"] for r in R]; assert len(set(names)) == 71
here = pathlib.Path(__file__).parent
(here/"records.json").write_text(json.dumps(R, ensure_ascii=False, indent=2), encoding="utf-8")

cats = collections.Counter(r["category"] for r in R)
stats = collections.Counter(r["status"] for r in R)
order = ["联网读取","视频制作","设计","内容写作","小红书运营","记忆与 Agent","交易投注","主人自己的项目","其他"]
lines = ["# GitHub 仓库与 Skill 记录","",
 "主人让装/存的 GitHub 仓库、项目、Skill 详细记录。分类整理，可搜索。每条都写明通俗用途：解决什么问题、主人能拿它做什么。","",
 f"总览：共 {len(R)} 条 · 已装 {stats['已装']} · 仅记录 {stats['仅记录']} · 未装 {stats['未装']} · 已失效 {stats['已失效']}","",
 "搜索方法：GitHub 页面按 `Ctrl+F`，或本地运行 `python3 search.py 关键词`。空间版在 Muse「GitHub 仓库记录」（slug github-cang-ku-ji-lu），数据文件 `records.json`。",""]
for c in order:
    lines += [f"## {c}（{cats[c]} 条）","","| 名称 | 用途（通俗说明） | 状态 | 备注 |","|---|---|---|---|"]
    for r in R:
        nm = f"[{r['name']}]({r['url']})" if r["url"] else r["name"]
        meta = " · ".join(x for x in [f"★{r['stars']}" if r["stars"] else "", r["updated"] or "", r["license"] or ""] if x)
        note = "；".join(x for x in [r["note"], meta] if x)
        lines.append(f"| {nm} | {r['usage']} | {r['status']} | {note} |")
    lines.append("")
lines += ["## 记录规则","","- 主人发仓库链接：先核实介绍，主人确认后装，装完记入本表。",
 "- 状态如实写：装不上/未装/只有代码的明确标注，不夸大。",
 "- 每条必须有通俗用途说明；核实不了的标注未核实，不编造。",
 "- 每次新增同步更新本仓库、records.json 和空间记录。","",
 "注：monesyilya3-Niko/novel-dissection-lab 已改名为 exoscribe（已记录，不重复）。",""]
(here/"README.md").write_text("\n".join(lines), encoding="utf-8")
print("total", len(R)); print("cats", dict(cats)); print("status", dict(stats))
print("no_url", [r["name"] for r in R if not r["url"]])

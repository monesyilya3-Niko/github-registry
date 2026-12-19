# Skill名单标注版

> 2026-12-19 按主人要求删去本地自建项（仅从名单删除，未删磁盘上的 skill），只留有公开仓库的自定义 skill 与系统内置 skill。用途取自本地 SKILL.md/README，仓库取自 git remote/skills-lock.json 并逐个联网核实可达。

| # | Skill | 用途 | 仓库地址 |
|---|---|---|---|
| 1 | ai-seo | AI 搜索优化：让内容被 ChatGPT、Perplexity、AI Overviews 等 AI 答案引用和推荐，排查竞品被引原因与 llms.txt 等问题 | https://github.com/coreyhaines31/marketingskills |
| 2 | anything2explainer | 给一个主题产出黑底 MG 风格科普讲解视频（Remotion 代码动画，配音、字幕、章节进度条，中英文，时长常用 3–5 分钟） | https://github.com/Vincentwei1021/anything2explainer |
| 3 | chrome-devtools-mcp | 让编码 agent 通过 DevTools MCP 控制并检查实时 Chrome 浏览器 | https://github.com/ChromeDevTools/chrome-devtools-mcp |
| 4 | demolab | Gemini 团队的创意、前端与实验类 agent skills 库，给编码 agent 可复用的手艺与工作流指导 | https://github.com/google-gemini/demolab |
| 5 | design.md | DESIGN.md 格式规范：用机器可读设计令牌加人类可读设计理由，向编码 agent 描述视觉身份/设计系统 | https://github.com/google-labs-code/design.md |
| 6 | find-skills | 帮助用户发现和安装 agent skills（用户问怎么做某事、找某个 skill、是否有现成 skill 时） | https://github.com/vercel-labs/skills（skills/find-skills，2026-12-19联网核实） |
| 7 | gzh-design | 微信公众号文章排版引擎：Markdown/Word/PDF/纯文本转可直接粘贴到公众号编辑器的 HTML，含主题、章节编号、目录、代码块、签名 | https://github.com/isjiamu/gzh-design-skill（2026-12-19联网核实） |
| 8 | hallmark | **A design skill for Claude Code, Codex, Cursor and OpenCode that refuses to look AI-generated.** | https://github.com/Nutlope/hallmark |
| 9 | huashu-motion | 商业级产品发布影片生成：coding agent 做动态图形、写配乐，用户指着画面改细节（launch film） | https://github.com/alchaincyf/huashu-motion |
| 10 | hyperframes | HeyGen 的 AI 视频编辑器（面向人和 agent）：描述视频、带素材或复刻喜欢的视频，生成可改到细节的真实项目 | https://github.com/heygen-com/hyperframes |
| 11 | lemo-opuscar | 99 种影片风格：选一种风格、带上故事，agent 全程用代码做出短片 | https://github.com/lemomo-ai/lemo-opuscar |
| 12 | lieflat-less-ai-tone | 三层去 AI 味：脚本检测分级报告加语义层判读，先给改前报告，确认后按白名单改写并复测对比 | https://github.com/larashero3-dotcom/lieflat-less-ai-tone |
| 13 | mcp-for-blender | Prompt-assisted 3D modeling, scene creation, and manipulation, driven by AI. | https://github.com/ahujasid/mcp-for-blender |
| 14 | modern-web-guidance | 把现代 Web 平台最佳实践与浏览器兼容数据嵌入编码 agent，避免旧式写法 | https://github.com/GoogleChrome/modern-web-guidance |
| 15 | muse-xkit | 免 API key、免 cookie 读 X：读帖、读评论、抓时间线、五语言搜索、趋势与关键词热度 | https://github.com/Jonnyhlkw/muse-xkit |
| 16 | openscreen | 免费开源录屏桌面应用：录屏并做成精修产品演示/讲解视频（Screen Studio 类开源替代） | https://github.com/getopenscreen/openscreen |
| 17 | pdf | PDF 处理：读取提取文本表格、合并拆分、旋转、加水印、填表、加密解密、提取图片、OCR | https://github.com/anthropics/skills |
| 18 | research | 深度调研：对高可信一手来源核查问题，结论存成仓库里的 Markdown 文件 | https://github.com/mattpocock/skills |
| 19 | seo-audit | SEO 审计诊断：流量下跌、页面不排名、技术 SEO、canonical/hreflang/重定向等问题 | https://github.com/coreyhaines31/marketingskills |
| 20 | stitch-skills | Stitch 设计技能集（Google Labs Stitch 相关设计 skills） | https://github.com/google-labs-code/stitch-skills |
| 21 | taste-skill | 让编码 agent 做专业公司级网站（figma.com/x.ai 水准），避免拼凑式通用布局 | https://github.com/Leonxlnx/taste-skill |
| 22 | universal-video-skills | 通用视频技能包（9 个）：提示词、镜头调度、多镜头故事、脸部一致性、对白音频、剪辑拼接、成片检查与 Veo 工作流 | https://github.com/svenkatreddy/universal-video-skills |
| 23 | web-design-guidelines | 按 Web Interface Guidelines 审查 UI 代码（可访问性、设计、UX 审计） | https://github.com/vercel-labs/agent-skills |
| 24 | writing-guidelines | 按 Writing Guidelines 审查文档/文案（写作风格、语气、文档审查） | https://github.com/vercel-labs/agent-skills |
| 25 | advertising-campaigns | 广告投放：明确业务、广告内容与目标结果（销售/线索/预订等）后策划执行投放 | 系统内置（/opt/muse/skills），无公开仓库 |
| 26 | business-brief | 商家简报：基于已连接的商家账号，给出改变下一步行动的关键发现与建议（只读） | 系统内置（/opt/muse/skills），无公开仓库 |
| 27 | business-finance | 记账与开票：对账核销、发票开具与收款跟进 | 系统内置（/opt/muse/skills），无公开仓库 |
| 28 | custom-connector-setup | 自定义连接器/MCP 接入：为无现成连接器的服务通过 API 或 MCP 建连接并保存文档 | 系统内置（/opt/muse/skills），无公开仓库 |
| 29 | customer-outreach | 客户触达：选受众与渠道（邮件/短信/通讯），守同意与退订规则发营销消息 | 系统内置（/opt/muse/skills），无公开仓库 |
| 30 | device-data | 读取 Muse 本地缓存的联系人与日历，删除本地副本不改配对设备 | 系统内置（/opt/muse/skills），无公开仓库 |
| 31 | documents | 文档/PDF/表格/演示文稿的读取、写作与修订，结论 tied to source，保留可编辑源文件 | 系统内置（/opt/muse/skills），无公开仓库 |
| 32 | email-management | 邮件查找、分类、起草与发送，保持线程、收件人与用户批准准确 | 系统内置（/opt/muse/skills），无公开仓库 |
| 33 | event-tickets | 活动票务：找对活动与座位，按含费总价比一手与转售票，购买/转让/转卖 | 系统内置（/opt/muse/skills），无公开仓库 |
| 34 | experience-booking | 体验活动预订：按地点、日期、人数找活动并比较预订 | 系统内置（/opt/muse/skills），无公开仓库 |
| 35 | file-hosting | 文件托管：把文件放到合适的人能打开的地方并返回安全链接 | 系统内置（/opt/muse/skills），无公开仓库 |
| 36 | financial-planning | 财务规划：做预算、测购买是否负担得起、规划还债 | 系统内置（/opt/muse/skills），无公开仓库 |
| 37 | fitness-tracking | 健身追踪：看活动、训练、睡眠、恢复与身体测量随时间的变化 | 系统内置（/opt/muse/skills），无公开仓库 |
| 38 | flight-booking | 机票预订：找最优完整行程，按核实总价与时长订票 | 系统内置（/opt/muse/skills），无公开仓库 |
| 39 | flight-tracking | 航班追踪：查航班实时状态，监控已订行程的时刻/登机口/取消/票价变化 | 系统内置（/opt/muse/skills），无公开仓库 |
| 40 | food-ordering | 订餐：外卖配送或到店自提一餐 | 系统内置（/opt/muse/skills），无公开仓库 |
| 41 | forget | 遗忘个人信息：按用户要求从记忆及其副本中删除指定信息 | 系统内置（/opt/muse/skills），无公开仓库 |
| 42 | form-design | 表单设计：问什么、怎么问、怎么读答案（表单工具/artifact 负责搭建） | 系统内置（/opt/muse/skills），无公开仓库 |
| 43 | generate_podcast | 播客制作：调研、写稿并产出播客节目，交付/发布/排期 | 系统内置（/opt/muse/skills），无公开仓库 |
| 44 | goals | 目标指导：帮用户创建并达成目标，跟进进度与变化 | 系统内置（/opt/muse/skills），无公开仓库 |
| 45 | groceries | 买菜与日用品：购物清单、每周补货、做饭食材，配送或自提 | 系统内置（/opt/muse/skills），无公开仓库 |
| 46 | health-review | 健康回顾：整理健康记录与近期变化，准备就诊问题清单 | 系统内置（/opt/muse/skills），无公开仓库 |
| 47 | home-control | 家居控制：控制家中设备与场景，确认每次变更到位 | 系统内置（/opt/muse/skills），无公开仓库 |
| 48 | home-search | 找房：按区域、预算、房型需求搜索并比较房源 | 系统内置（/opt/muse/skills），无公开仓库 |
| 49 | hotel-booking | 酒店预订：跨酒店站/预订平台/短租按全程价、位置、房型条款比较并订房 | 系统内置（/opt/muse/skills），无公开仓库 |
| 50 | image-search | 图片搜索：按文字查询找公开图片 URL 与来源页 | 系统内置（/opt/muse/skills），无公开仓库 |
| 51 | knowledge-organization | 笔记/笔记本/文档的查找、添加与整理（Notion、Evernote、Google Docs/Drive 等），保持原有结构 | 系统内置（/opt/muse/skills），无公开仓库 |
| 52 | live-page-checks | 价格库存核查：读已知店铺商品页的近期副本核当前价/库存/有货 | 系统内置（/opt/muse/skills），无公开仓库 |
| 53 | marketplaces | 二手市场：在 eBay/Facebook Marketplace/Craigslist 等买、卖或估价二手物品 | 系统内置（/opt/muse/skills），无公开仓库 |
| 54 | media-library | 媒体库：搜索查看用户照片库（含已连接设备相册） | 系统内置（/opt/muse/skills），无公开仓库 |
| 55 | meeting-follow-up | 会议跟进：把会议笔记/转录/录音转成决定、负责人行动项与纪要 | 系统内置（/opt/muse/skills），无公开仓库 |
| 56 | messaging | 代发消息：从用户自己的账号（WhatsApp/Messenger/Slack 等）给他人发消息并跟进结果 | 系统内置（/opt/muse/skills），无公开仓库 |
| 57 | mortgage-comparison | 房贷比较：按同等贷款额/期限/利率类型比较各家房贷报价 | 系统内置（/opt/muse/skills），无公开仓库 |
| 58 | muse-early-access | Muse 抢先体验：加入/查询/退出 Muse 通用抢先体验计划 | 系统内置（/opt/muse/skills），无公开仓库 |
| 59 | muse-feedback | Muse 反馈：向 Muse 团队提交功能请求与反馈 | 系统内置（/opt/muse/skills），无公开仓库 |
| 60 | muse_db | Database inspection with `muse.db` | 系统内置（/opt/muse/skills），无公开仓库 |
| 61 | music-discovery | 音乐发现：找准确录音、推荐音乐、建/改播放列表并在目标设备播放 | 系统内置（/opt/muse/skills），无公开仓库 |
| 62 | place-discovery | 地点发现：找餐厅/咖啡馆/商店/公园/景点并核实位置、营业时间、评分 | 系统内置（/opt/muse/skills），无公开仓库 |
| 63 | proactive-work | 主动工作：私有副本在后台未受托先行准备，把结果交回主对话 | 系统内置（/opt/muse/skills），无公开仓库 |
| 64 | remember-products | 记住商品：保存用户选的商品到清单，再次以商品卡展示 | 系统内置（/opt/muse/skills），无公开仓库 |
| 65 | restaurant-reservations | 餐厅订位：找有真实空桌的餐厅，订位/改位/取消 | 系统内置（/opt/muse/skills），无公开仓库 |
| 66 | scheduling | 跨人/日历/时区找时间、占位、发邀请、分享预约链接或订会议 | 系统内置（/opt/muse/skills），无公开仓库 |
| 67 | self-awareness | 自我认知：从实际文件与工作区状态回答关于自身的问题，不靠猜测 | 系统内置（/opt/muse/skills），无公开仓库 |
| 68 | share-ideas | 用户明确要求时发布可移植的 Muse Idea 并生成分享链接 | 系统内置（/opt/muse/skills），无公开仓库 |
| 69 | shopping | 找高质量低价商品、比价、评价与购买（杂货和现成餐食除外），帮用户省钱 | 系统内置（/opt/muse/skills），无公开仓库 |
| 70 | smb-product-shots | 商品图美化：把在售物品照片修得更好看用于店铺/上架/分享 | 系统内置（/opt/muse/skills），无公开仓库 |
| 71 | social-content-performance | 社媒内容表现：分析帖子数据、账号表现与下一步发什么 | 系统内置（/opt/muse/skills），无公开仓库 |
| 72 | social-publishing | 社媒发布：按账号与受众规划、撰写并发布社交内容 | 系统内置（/opt/muse/skills），无公开仓库 |
| 73 | spoken-audio | 语音音频：发语音消息、为 artifact/定时任务配旁白、朗读文本成音频 | 系统内置（/opt/muse/skills），无公开仓库 |
| 74 | store-operations | 店铺运营：管理商品目录、库存、订单、退款与履约 | 系统内置（/opt/muse/skills），无公开仓库 |
| 75 | subscription-status | 订阅状态：回答 Muse 订阅/套餐/用量/token/重置时间与价格问题 | 系统内置（/opt/muse/skills），无公开仓库 |
| 76 | task-management | 任务管理：管理用户自己的任务清单与承诺事项 | 系统内置（/opt/muse/skills），无公开仓库 |
| 77 | transcribe-recordings | 录音转录：把音频/视频分段转成文字，可断点续转 | 系统内置（/opt/muse/skills），无公开仓库 |
| 78 | translation | 翻译：先定目标语言、地区、受众与用途再译 | 系统内置（/opt/muse/skills），无公开仓库 |
| 79 | trip-planning | 行程规划：把航班、住宿、交通、餐饮活动协调成一份可行行程 | 系统内置（/opt/muse/skills），无公开仓库 |
| 80 | trip-transport | 行程交通：比较预订租车/火车/渡轮/巴士/单车/打车/机场接送 | 系统内置（/opt/muse/skills），无公开仓库 |
| 81 | wearables-comms | 眼镜通话短信：通过智能眼镜打原生电话、发短信 | 系统内置（/opt/muse/skills），无公开仓库 |
| 82 | wide-research | 广域调研：多子代理并行对大量独立对象做同一调研，汇总成统一结果 | 系统内置（/opt/muse/skills），无公开仓库 |
| 83 | workout-planning | 训练计划：按目标、伤病限制、时间器材制定或调整训练计划 | 系统内置（/opt/muse/skills），无公开仓库 |

共 83 项：有公开仓库的自定义 skill 24 个（22 个唯一 GitHub 仓库，marketingskills 与 agent-skills 各含 2 个 skill）+ 系统内置 59 个。本地自建 25 项与 skills-lock.json 锁定文件 1 项已从名单删除（磁盘文件未动）。隐藏目录 .agents/.claude 为 ai-seo、pdf、research、seo-audit、web-design-guidelines、writing-guidelines 6 个 skill 的副本/软链，不重复计数。

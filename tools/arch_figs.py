import cairosvg, pathlib, math, io
from PIL import Image
base=pathlib.Path.home()/"workspace/wechat-article-skill/articles/personal-agent-enterprise/assets"
bg=Image.open(base/"底图.webp").convert("RGB").resize((1600,1400))
def esc(s): return s.replace('&','&amp;')
def head(title,core,accent):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1400" viewBox="0 0 1600 1400" font-family="Noto Sans CJK SC">
<defs><linearGradient id="acc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="#059669"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{accent}" stop-opacity=".5"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="12" stdDeviation="16" flood-color="#000" flood-opacity=".45"/></filter></defs>
<rect width="1600" height="1400" fill="#04241a" fill-opacity=".35"/>
<text x="70" y="105" font-size="66" font-weight="bold" fill="#fff">{esc(title)}</text>
<rect x="70" y="132" width="10" height="50" rx="5" fill="url(#acc)"/>
<text x="102" y="170" font-size="39" fill="#a7f3d0">{esc(core)}</text>'''
def card(x,y,w,h,t,lines,accent,fs=30):
    body=''.join(f'<text x="{x+32}" y="{y+104+i*44}" font-size="{fs}" fill="#334155">{esc(l)}</text>' for i,l in enumerate(lines))
    return f'''<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="#ffffff" fill-opacity=".97"/>
<rect x="{x}" y="{y}" width="{w}" height="10" rx="5" fill="url(#acc)"/>
<circle cx="{x+42}" cy="{y+52}" r="9" fill="{accent}"/>
<text x="{x+66}" y="{y+65}" font-size="37" font-weight="bold" fill="#065f46">{esc(t)}</text>{body}</g>'''
def bottom(feat,cap,pros,cons,accent):
    y=1010
    s=card(70,y,470,320,"特性",feat,accent,29)
    s+=card(565,y,470,320,"能力",cap,accent,29)
    lines=[f"✓ {p}" for p in pros]+[f"× {c}" for c in cons]
    s+=card(1060,y,470,320,"优缺点",lines,accent,29)
    return s+'</svg>'
def save(name,svg):
    png=cairosvg.svg2png(bytestring=svg.encode())
    fg=Image.open(io.BytesIO(png)).convert("RGBA")
    out=bg.copy(); out.paste(fg,(0,0),fg); out.save(base/name)

# OpenClaw hub
s=head("OpenClaw","核心：一个 Gateway 管所有入口 · 文件就是 Agent 本人","#f87171")
cx,cy=800,590
nodes=[("微信 / Telegram",["24+ 渠道汇入一个进程"]),("Slack / Discord",["团队入口 · 群聊机器人"]),("Web UI / CLI",["管理台 · 调试 · 配置"]),("任意模型",["Claude · DeepSeek 随便换"]),("工具 / Skill",["exec · 浏览器 · 消息发送"]),("文件记忆",["SOUL · AGENTS · MEMORY.md"])]
for i,(t,b) in enumerate(nodes):
    a=math.radians(i*60-90); x=int(cx+550*math.cos(a))-200; y=int(cy+300*math.sin(a))-82
    s+=f'<line x1="{cx}" y1="{cy}" x2="{x+200}" y2="{y+82}" stroke="#6ee7b7" stroke-width="3" stroke-dasharray="8 7" opacity=".85"/>'
    s+=card(x,y,400,164,t,b,"#f87171",29)
s+=f'''<circle cx="{cx}" cy="{cy}" r="200" fill="url(#glow)"/><g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="180" fill="url(#acc)"/>
<text x="{cx}" y="{cy-46}" text-anchor="middle" font-size="54" font-weight="bold" fill="#fff">Gateway</text>
<text x="{cx}" y="{cy+12}" text-anchor="middle" font-size="35" fill="#ecfdf5">单进程控制面</text>
<text x="{cx}" y="{cy+62}" text-anchor="middle" font-size="31" fill="#d1fae5">会话 · 调度 · 鉴权 · 插件</text></g>'''
s+=bottom(["开源自托管 · 近40万星","记忆=Markdown文件","混合检索70%向量+30%关键词"],
 ["全渠道常驻 · 心跳主动干活","任意模型 · 子Agent并行","文件/命令/浏览器全权限"],
 ["数据不出自己机器","记忆透明可审计可备份"],
 ["沙箱默认关 · 安全自理","无技术人运维会崩"],"#f87171")
save("架构-OpenClaw.png",s)

# Hermes loop
s=head("Hermes Agent","核心：学习回路 · 干完的活自动变成经验，越用越熟","#fbbf24")
cx,cy=800,590
steps=[("① 接任务",["CLI / 20 平台网关"]),("② AIAgent 执行",["60+工具 · 7种后端"]),("③ 人工修正",["话术与流程纠偏"]),("④ 沉淀 Skill",["自动写 SKILL.md"]),("⑤ 下次复用",["老员工水平直接干"])]
pts=[]
for i,(t,b) in enumerate(steps):
    a=math.radians(i*72-90); pts.append((int(cx+525*math.cos(a)),int(cy+295*math.sin(a))))
for i in range(5):
    x1,y1=pts[i]; x2,y2=pts[(i+1)%5]
    s+=f'<path d="M{x1},{y1} Q{cx},{cy} {x2},{y2}" fill="none" stroke="#fcd34d" stroke-width="3" stroke-dasharray="8 7" opacity=".7"/>'
for (t,b),(px,py) in zip(steps,pts): s+=card(px-200,py-82,400,164,t,b,"#fbbf24",29)
s+=f'''<circle cx="{cx}" cy="{cy}" r="190" fill="url(#glow)"/><g filter="url(#sh)"><ellipse cx="{cx}" cy="{cy}" rx="200" ry="150" fill="url(#acc)"/>
<text x="{cx}" y="{cy-38}" text-anchor="middle" font-size="44" font-weight="bold" fill="#fff">记忆分层</text>
<text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="32" fill="#ecfdf5">常驻提示词保缓存</text>
<text x="{cx}" y="{cy+62}" text-anchor="middle" font-size="32" fill="#d1fae5">SQLite 历史召回</text></g>'''
s+=bottom(["Nous开源 · MIT · 26万星","提示词稳定省缓存钱","网关默认fail-closed更安全"],
 ["自动生成Skill复利","Docker/SSH/云后端任选","客服巡检报价越干越熟"],
 ["经验沉淀行业最强","安全默认比OpenClaw严"],
 ["终端优先 · 部署门槛高","生态热度不如OpenClaw"],"#fbbf24")
save("架构-Hermes.png",s)

# Muse
s=head("Meta Muse","核心：批准流 · Agent 起草，人来批准，责任不外包","#60a5fa")
s+=card(70,320,430,440,"你 · 决策者",["App / WhatsApp 派活","审核 · 批准 · 否决","发邮件付款先过你","责任始终在人手里"],"#60a5fa",32)
s+='<text x="522" y="570" font-size="88" fill="#6ee7b7">›</text>'
s+=card(585,320,430,440,"Secure VM",["每人一台专属云电脑","浏览器 · 文件 · 定时任务","关掉 App 后台继续干","目标推进完回来汇报"],"#60a5fa",32)
s+='<text x="1037" y="570" font-size="88" fill="#6ee7b7">›</text>'
s+=card(1100,320,430,440,"Sentinel 守门员",["出网动作逐一审查","凭据保险库 Agent 不可读","每一步动作可审计","记忆可看可删可遗忘"],"#f87171",32)
s+=card(330,805,940,150,"小企业连接器生态",["Shopify · QuickBooks · Canva · Slack · Zoom · 社媒商业账号"],"#60a5fa",30)
s+=bottom(["2026.9发布 · 免费起步","Power $20 / Maximum $100","专推小企业版"],
 ["评论回复123条店主审核","竞品监测每周省5小时","后台常驻推进目标"],
 ["批准流最懂中小企业","零部署零运维"],
 ["闭源托管 · 数据在Meta云","国内生态进不来"],"#60a5fa")
save("架构-Muse.png",s)

# Dots
s=head("OpenAI Dots","核心：专员编制 · Agent 写进组织架构图，按岗位管","#a78bfa")
s+=card(545,225,510,165,"老板 / 团队",["ChatGPT · Slack · Teams 派活"],"#a78bfa",30)
s+='<path d="M800,390 V455 M300,455 H1300 M300,455 V520 M800,455 V520 M1300,455 V520" stroke="#c4b5fd" stroke-width="4" fill="none"/>'
s+=card(70,520,460,270,"主 dot",["服务你个人","云电脑+浏览器常驻","主动汇报要你决策"],"#a78bfa",32)
s+=card(570,520,460,270,"专员 dot · 客服岗",["独立身份与凭据","深接业务系统","IT 配发硬件"],"#a78bfa",32)
s+=card(1070,520,460,270,"专员 dot · 运营岗",["按岗位配权限","按岗位查审计","离职交接不乱"],"#a78bfa",32)
s+=card(300,830,1000,125,"4000+ 应用连接",["发现与执行分离 · 动手先过审批规则 · 密码保存不可见"],"#a78bfa",30)
s+=bottom(["2026.9 DevDay发布","12月下放Plus $20","Slack/Teams原生入口"],
 ["常驻推进目标不中断","专员编制企业级治理","4000+应用生态"],
 ["组织模型全场最企业","OpenAI生态迁移成本低"],
 ["模型锁定GPT系","记忆不可见不可导出"],"#a78bfa")
save("架构-Dots.png",s)

# Claude
s=head("Claude Duet / Cowork","核心：判断力 · 只在需要时打扰你，交成品不交草稿","#fb923c")
s+=card(70,290,450,340,"巡查",["每几小时扫连接账号","邮箱 · Slack · 未付发票","工资单预审"],"#fb923c",32)
s+='<text x="542" y="480" font-size="88" fill="#fdba74">›</text>'
s+=card(605,290,450,340,"分诊判断",["什么需要你","什么可以等","什么必须先问"],"#fb923c",32)
s+='<text x="1077" y="480" font-size="88" fill="#fdba74">›</text>'
s+=card(1140,290,390,340,"晨间简报",["重要事项清单","催款草稿待批准","只报真有事的"],"#fb923c",32)
s+=card(70,685,715,270,"Cowork 交成品",["文档 · 表格 · PPT 带引用来源","Projects 持久工作区上下文不串味","子 Agent 并行 · 插件按角色装"],"#fb923c",31)
s+=card(815,685,715,270,"云会话 + 定时",["与 Claude Code 同一套架构","隔离环境关机续跑","/schedule 自动周报简报"],"#fb923c",31)
s+=bottom(["Duet主动 · Cowork派活","Pro $20起含Cowork","护栏全场最严"],
 ["成品质量最高带引用","主动巡查不乱打扰","知识工作全覆盖"],
 ["判断力与质量双冠","文档报表研究最对路"],
 ["付费才有 · 用量烧得快","区域与套餐仍有限制"],"#fb923c")
save("架构-Claude.png",s)

# WorkBuddy
s=head("腾讯 WorkBuddy","核心：生态位置 · 长在企业微信里，零迁移零说服","#38bdf8")
layers=[("入口层","企业微信 / 微信远程派活 · PC · 网页"),("连接器层","腾讯文档 · QQ邮箱 · 腾讯会议 · 乐享知识库 · MCP"),("技能层","7 万+ 技能市场 · 团队专属技能库"),("专家层","100+ 领域专家：法务 · 投研 · 招聘 · 营销"),("模型层","12 模型自由切换：混元 · DeepSeek · GLM · Kimi")]
y=240
for i,(t,b) in enumerate(layers):
    s+=f'''<g filter="url(#sh)"><rect x="170" y="{y}" width="1260" height="122" rx="24" fill="#ffffff" fill-opacity="{1-i*.06}"/>
<rect x="170" y="{y}" width="340" height="122" rx="24" fill="url(#acc)"/><rect x="460" y="{y}" width="50" height="122" fill="url(#acc)"/>
<text x="230" y="{y+76}" font-size="41" font-weight="bold" fill="#fff">{t}</text>
<text x="560" y="{y+74}" font-size="34" fill="#334155">{esc(b)}</text></g>'''
    y+=142
s+=bottom(["2026.3上线 · 腾讯云出品","云端大脑+本地执行","企业治理：权限/审计/白名单"],
 ["周报合同知识库群纪要","IM远程操控电脑干活","12模型不绑定一家"],
 ["国内生态位置无敌","企业采购必答题全齐"],
 ["深度研究能力一般","订阅+积分要算账"],"#38bdf8")
save("架构-WorkBuddy.png",s)

# Kimi
s=head("Kimi Work","核心：本地并行 · 300 子 Agent 蜂群，一个人顶一个组","#e879f9")
cx,cy=800,575
for i in range(10):
    a=math.radians(i*36-90); x=int(cx+600*math.cos(a))-105; y=int(cy+300*math.sin(a))-60
    s+=f'<line x1="{cx}" y1="{cy}" x2="{x+105}" y2="{y+60}" stroke="#f0abfc" stroke-width="2.5" stroke-dasharray="7 7" opacity=".75"/>'
    s+=f'''<g filter="url(#sh)"><rect x="{x}" y="{y}" width="210" height="120" rx="22" fill="#fff"/>
<circle cx="{x+105}" cy="{y+44}" r="18" fill="url(#acc)"/><text x="{x+105}" y="{y+96}" text-anchor="middle" font-size="30" fill="#065f46">子 Agent</text></g>'''
s+=f'''<circle cx="{cx}" cy="{cy}" r="210" fill="url(#glow)"/><g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="188" fill="url(#acc)"/>
<text x="{cx}" y="{cy-50}" text-anchor="middle" font-size="48" font-weight="bold" fill="#fff">长上下文核心</text>
<text x="{cx}" y="{cy+10}" text-anchor="middle" font-size="34" fill="#ecfdf5">桌面本地执行</text>
<text x="{cx}" y="{cy+60}" text-anchor="middle" font-size="34" fill="#d1fae5">数据不出设备</text></g>'''
s+=bottom(["桌面原生 Win/Mac","WebBridge浏览器自动化","本地Python/Shell直跑"],
 ["300子Agent并行调研","海量文件批量处理","长周期任务不断线"],
 ["隐私与并行双强","分析师研究员外挂"],
 ["无IM生态绑定","团队治理弱于WorkBuddy"],"#e879f9")
save("架构-KimiWork.png",s)

# Manus
s=head("Manus / Cue","核心：独立身份 · 有邮箱电话钱包的真·数字员工","#2dd4bf")
s+=f'''<g filter="url(#sh)"><rect x="190" y="250" width="1220" height="680" rx="42" fill="#ffffff"/>
<path d="M190,292 a42,42 0 0 1 42,-42 h1136 a42,42 0 0 1 42,42 v130 h-1220 z" fill="url(#acc)"/>
<text x="265" y="355" font-size="58" font-weight="bold" fill="#fff">AGENT 身份证</text>
<text x="1050" y="355" font-size="34" fill="#d1fae5">DIGITAL EMPLOYEE</text>
<circle cx="425" cy="660" r="150" fill="url(#glow)"/><circle cx="425" cy="660" r="130" fill="url(#acc)"/>
<text x="425" y="688" text-anchor="middle" font-size="68" font-weight="bold" fill="#fff">Cue</text></g>'''
rows=[("邮箱","agent@自有域名"),("电话","独立号码 · 能接电话"),("钱包","预算内自主付款"),("电脑","云沙盒 · 浏览器 · 工具链")]
for i,(k,v) in enumerate(rows):
    y=545+i*92
    s+=f'<text x="650" y="{y}" font-size="40" font-weight="bold" fill="#065f46">{k}</text><text x="810" y="{y}" font-size="40" fill="#334155">{esc(v)}</text>'
    if i<3: s+=f'<line x1="650" y1="{y+32}" x2="1340" y2="{y+32}" stroke="#e2e8f0" stroke-width="2"/>'
s+=bottom(["云沙盒自主交付","免费300积分/天 · Pro $20起","Cue独立身份线"],
 ["调研幻灯片网站一句话","接电话付款对外沟通","零部署开箱即用"],
 ["形态最激进最像员工","交付型任务强"],
 ["积分消耗快成本高","国内可用性受限"],"#2dd4bf")
save("架构-Manus.png",s)
print("done")

import cairosvg, pathlib, math
base=pathlib.Path.home()/"workspace/wechat-article-skill/articles/personal-agent-enterprise/assets"
def esc(s): return s.replace('&','&amp;')
def head(title,core,accent="#34d399"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1050" viewBox="0 0 1600 1050" font-family="Noto Sans CJK SC">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#06281a"/><stop offset=".55" stop-color="#0b3d24"/><stop offset="1" stop-color="#0e5230"/></linearGradient>
<linearGradient id="acc" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="#059669"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{accent}" stop-opacity=".45"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity=".35"/></filter>
</defs>
<rect width="1600" height="1050" fill="url(#bg)"/>
<circle cx="1420" cy="80" r="380" fill="url(#glow)"/><circle cx="120" cy="980" r="340" fill="url(#glow)"/>
<g opacity=".14" stroke="#a7f3d0">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="1050"/>' for x in range(0,1601,100))}</g>
<text x="70" y="105" font-size="62" font-weight="bold" fill="#fff">{esc(title)}</text>
<rect x="70" y="132" width="10" height="46" rx="5" fill="url(#acc)"/>
<text x="100" y="166" font-size="37" fill="#a7f3d0">{esc(core)}</text>'''
def card(x,y,w,h,t,b,accent="#34d399",fs=31):
    lines=b.split('\n')
    body=''.join(f'<text x="{x+34}" y="{y+108+i*46}" font-size="{fs}" fill="#334155">{esc(l)}</text>' for i,l in enumerate(lines))
    return f'''<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="#ffffff" fill-opacity=".97"/>
<rect x="{x}" y="{y}" width="{w}" height="10" rx="5" fill="url(#acc)"/>
<circle cx="{x+44}" cy="{y+52}" r="9" fill="{accent}"/>
<text x="{x+68}" y="{y+64}" font-size="37" font-weight="bold" fill="#065f46">{esc(t)}</text>{body}</g>'''
def foot(text):
    return f'''<g filter="url(#sh)"><rect x="70" y="922" width="1460" height="88" rx="24" fill="#065f46" fill-opacity=".92"/>
<rect x="70" y="922" width="10" height="88" rx="5" fill="url(#acc)"/>
<text x="115" y="978" font-size="37" fill="#ecfdf5">{esc(text)}</text></g></svg>'''
def save(name,svg): cairosvg.svg2png(bytestring=svg.encode(),write_to=str(base/name),scale=1)

# OpenClaw hub
s=head("OpenClaw","核心：一个 Gateway 管所有入口 · 文件就是 Agent","#f87171")
cx,cy=800,565
nodes=[("微信 / Telegram","24+ 渠道汇入"),("Slack / Discord","团队入口"),("Web UI / CLI","管理与调试"),("任意模型","Claude · DeepSeek"),("工具 / Skill","exec · 浏览器 · 消息"),("文件记忆","SOUL · MEMORY.md")]
for i,(t,b) in enumerate(nodes):
    a=math.radians(i*60-90); x=int(cx+545*math.cos(a))-185; y=int(cy+295*math.sin(a))-78
    s+=f'<line x1="{cx}" y1="{cy}" x2="{x+185}" y2="{y+78}" stroke="#6ee7b7" stroke-width="3" stroke-dasharray="8 7" opacity=".8"/>'
    s+=card(x,y,370,156,t,b,"#f87171")
s+=f'''<circle cx="{cx}" cy="{cy}" r="185" fill="url(#glow)"/><g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="168" fill="url(#acc)"/>
<text x="{cx}" y="{cy-42}" text-anchor="middle" font-size="52" font-weight="bold" fill="#fff">Gateway</text>
<text x="{cx}" y="{cy+14}" text-anchor="middle" font-size="34" fill="#ecfdf5">单进程控制面</text>
<text x="{cx}" y="{cy+62}" text-anchor="middle" font-size="30" fill="#d1fae5">会话 · 调度 · 鉴权</text></g>'''
s+=foot("产品价值：记忆透明可审计，数据不出自己机器 · 代价：沙箱默认关，安全自理")
save("架构-OpenClaw.png",s)

# Hermes loop
s=head("Hermes Agent","核心：学习回路 · 越用越熟，经验即资产","#fbbf24")
cx,cy=800,565
steps=[("① 接任务","CLI / 20 平台网关"),("② AIAgent 执行","60+ 工具 · 7 种后端"),("③ 人工修正","话术与流程纠偏"),("④ 沉淀 Skill","自动写 SKILL.md"),("⑤ 下次复用","老员工水平")]
pts=[]
for i,(t,b) in enumerate(steps):
    a=math.radians(i*72-90); x=int(cx+520*math.cos(a))-195; y=int(cy+290*math.sin(a))-85; pts.append((x+195,y+85))
for i in range(5):
    x1,y1=pts[i]; x2,y2=pts[(i+1)%5]
    s+=f'<path d="M{x1},{y1} Q{cx},{cy} {x2},{y2}" fill="none" stroke="#fcd34d" stroke-width="3" stroke-dasharray="8 7" opacity=".65"/>'
for (t,b),(px,py) in zip(steps,pts): s+=card(px-195,py-85,390,170,t,b,"#fbbf24")
s+=f'''<circle cx="{cx}" cy="{cy}" r="175" fill="url(#glow)"/><g filter="url(#sh)"><ellipse cx="{cx}" cy="{cy}" rx="185" ry="140" fill="url(#acc)"/>
<text x="{cx}" y="{cy-34}" text-anchor="middle" font-size="42" font-weight="bold" fill="#fff">记忆分层</text>
<text x="{cx}" y="{cy+20}" text-anchor="middle" font-size="31" fill="#ecfdf5">常驻提示词保缓存</text>
<text x="{cx}" y="{cy+64}" text-anchor="middle" font-size="31" fill="#d1fae5">SQLite 历史召回</text></g>'''
s+=foot("适合重复流程的复利场景 · 代价：终端优先，部署门槛高")
save("架构-Hermes.png",s)

# Muse gate flow
s=head("Meta Muse","核心：批准流 · Agent 起草，人来批准","#60a5fa")
s+=card(70,300,430,430,"你 · 决策者","App / WhatsApp 派活\n审核 · 批准 · 否决\n责任始终在人手里","#60a5fa",33)
s+='<text x="522" y="545" font-size="84" fill="#6ee7b7">›</text>'
s+=card(585,300,430,430,"Secure VM","每人一台云电脑\n浏览器 · 文件 · 定时任务\n关掉 App 继续干","#60a5fa",33)
s+='<text x="1037" y="545" font-size="84" fill="#6ee7b7">›</text>'
s+=card(1100,300,430,430,"Sentinel 守门员","出网动作逐一审查\n凭据保险库不可读\n每一步可审计","#f87171",33)
s+=card(380,775,840,118,"连接器生态","Shopify · QuickBooks · Slack · Zoom · 社媒商业账号","#60a5fa",30)
s+=foot("小企业最稳的姿势 · 代价：闭源托管，国内生态进不来")
save("架构-Muse.png",s)

# Dots org
s=head("OpenAI Dots","核心：专员编制 · Agent 写进组织架构图","#a78bfa")
s+=card(560,215,480,150,"老板 / 团队","ChatGPT · Slack · Teams 派活","#a78bfa")
s+='<path d="M800,365 V425 M300,425 H1300 M300,425 V490 M800,425 V490 M1300,425 V490" stroke="#c4b5fd" stroke-width="4" fill="none"/>'
s+=card(70,490,460,250,"主 dot","服务你个人\n云电脑 + 浏览器常驻","#a78bfa",33)
s+=card(570,490,460,250,"专员 dot · 客服岗","独立身份与凭据\n深接业务系统","#a78bfa",33)
s+=card(1070,490,460,250,"专员 dot · 运营岗","IT 配发硬件\n按岗位配权限审计","#a78bfa",33)
s+=card(330,785,940,118,"4000+ 应用连接","发现与执行分离 · 动手先过审批规则 · 密码不可见","#a78bfa",30)
s+=foot("已在 OpenAI 生态迁移成本最低 · 代价：模型锁定，记忆不可导出")
save("架构-Dots.png",s)

# Claude funnel
s=head("Claude Duet / Cowork","核心：判断力 · 只在需要时打扰你","#fb923c")
s+=card(70,265,450,320,"巡查","每几小时扫连接账号\n邮箱 · Slack · 未付发票","#fb923c",33)
s+='<text x="542" y="450" font-size="84" fill="#fdba74">›</text>'
s+=card(605,265,450,320,"分诊判断","什么需要你\n什么可以等\n什么必须先问","#fb923c",33)
s+='<text x="1077" y="450" font-size="84" fill="#fdba74">›</text>'
s+=card(1140,265,390,320,"晨间简报","重要事项清单\n催款草稿待你批准","#fb923c",33)
s+=card(70,645,715,250,"Cowork 交成品","文档 · 表格 · PPT 带引用来源\nProjects 持久工作区 · 子 Agent 并行","#fb923c",32)
s+=card(815,645,715,250,"云会话 + 定时","与 Claude Code 同架构\n关机续跑 · /schedule 自动周报","#fb923c",32)
s+=foot("知识工作质量最高 · 代价：付费才有，用量消耗快")
save("架构-Claude.png",s)

# WorkBuddy stack
s=head("腾讯 WorkBuddy","核心：生态位置 · 长在企业微信里","#38bdf8")
layers=[("入口层","企业微信 / 微信远程派活 · PC · 网页"),("连接器层","腾讯文档 · QQ邮箱 · 腾讯会议 · 乐享知识库 · MCP"),("技能层","7 万+ 技能市场 · 团队专属技能库"),("专家层","100+ 领域专家：法务 · 投研 · 招聘 · 营销"),("模型层","12 模型自由切换：混元 · DeepSeek · GLM · Kimi")]
y=225
for i,(t,b) in enumerate(layers):
    op=1-i*.07
    s+=f'''<g filter="url(#sh)"><rect x="190" y="{y}" width="1220" height="118" rx="24" fill="#ffffff" fill-opacity="{op}"/>
<rect x="190" y="{y}" width="330" height="118" rx="24" fill="url(#acc)"/><rect x="470" y="{y}" width="50" height="118" fill="url(#acc)"/>
<text x="245" y="{y+74}" font-size="40" font-weight="bold" fill="#fff">{t}</text>
<text x="565" y="{y+72}" font-size="34" fill="#334155">{esc(b)}</text></g>'''
    y+=138
s+=foot("国内零迁移首选试点 · 代价：深度研究一般，积分要算账")
save("架构-WorkBuddy.png",s)

# Kimi swarm
s=head("Kimi Work","核心：本地并行 · 一个人顶一个组","#e879f9")
cx,cy=800,520
for i in range(10):
    a=math.radians(i*36-90); x=int(cx+590*math.cos(a))-100; y=int(cy+265*math.sin(a))-58
    s+=f'<line x1="{cx}" y1="{cy}" x2="{x+100}" y2="{y+58}" stroke="#f0abfc" stroke-width="2.5" stroke-dasharray="7 7" opacity=".7"/>'
    s+=f'''<g filter="url(#sh)"><rect x="{x}" y="{y}" width="200" height="116" rx="22" fill="#fff"/>
<circle cx="{x+100}" cy="{y+42}" r="17" fill="url(#acc)"/><text x="{x+100}" y="{y+92}" text-anchor="middle" font-size="29" fill="#065f46">子 Agent</text></g>'''
s+=f'''<circle cx="{cx}" cy="{cy}" r="200" fill="url(#glow)"/><g filter="url(#sh)"><circle cx="{cx}" cy="{cy}" r="178" fill="url(#acc)"/>
<text x="{cx}" y="{cy-48}" text-anchor="middle" font-size="46" font-weight="bold" fill="#fff">长上下文核心</text>
<text x="{cx}" y="{cy+8}" text-anchor="middle" font-size="33" fill="#ecfdf5">桌面本地执行</text>
<text x="{cx}" y="{cy+56}" text-anchor="middle" font-size="33" fill="#d1fae5">数据不出设备</text></g>'''
s+=card(70,795,715,118,"Agent Swarm","最多 300 子 Agent 并行调研 / 批处理","#e879f9",30)
s+=card(815,795,715,118,"WebBridge + 本地脚本","浏览器自动化 · Python/Shell · 定时任务","#e879f9",30)
s+=foot("文件与调研强项 · 代价：无 IM 生态，团队治理弱")
save("架构-KimiWork.png",s)

# Manus ID card
s=head("Manus / Cue","核心：独立身份 · 真 · 数字员工主体","#2dd4bf")
s+=f'''<g filter="url(#sh)"><rect x="200" y="240" width="1200" height="600" rx="40" fill="#ffffff"/>
<path d="M200,280 a40,40 0 0 1 40,-40 h1120 a40,40 0 0 1 40,40 v120 h-1200 z" fill="url(#acc)"/>
<text x="270" y="345" font-size="56" font-weight="bold" fill="#fff">AGENT 身份证</text>
<text x="1080" y="345" font-size="34" fill="#d1fae5">DIGITAL EMPLOYEE</text>
<circle cx="420" cy="620" r="135" fill="url(#glow)"/><circle cx="420" cy="620" r="118" fill="url(#acc)"/>
<text x="420" y="645" text-anchor="middle" font-size="64" font-weight="bold" fill="#fff">Cue</text></g>'''
rows=[("邮箱","agent@自有域名"),("电话","独立号码，能接电话"),("钱包","预算内自主付款"),("电脑","云沙盒 · 浏览器 · 工具链")]
for i,(k,v) in enumerate(rows):
    y=510+i*82
    s+=f'<text x="640" y="{y}" font-size="38" font-weight="bold" fill="#065f46">{k}</text><text x="790" y="{y}" font-size="38" fill="#334155">{esc(v)}</text>'
    if i<3: s+=f'<line x1="640" y1="{y+28}" x2="1330" y2="{y+28}" stroke="#e2e8f0" stroke-width="2"/>'
s+=foot("形态最激进 · 代价：积分烧得快，国内可用性受限")
save("架构-Manus.png",s)
print("done")

#!/usr/bin/env python3
"""推送到微信公众号草稿箱。用法:
  WECHAT_APPID=xxx WECHAT_SECRET=yyy python3 push.py
凭证只从环境变量读，不落盘。需先把本机公网IP加入公众号后台IP白名单。
"""
import os, sys, json, urllib.request, mimetypes, uuid

APPID = os.environ.get("WECHAT_APPID")
SECRET = os.environ.get("WECHAT_SECRET")
if not APPID or not SECRET:
    sys.exit("请设置环境变量 WECHAT_APPID 和 WECHAT_SECRET")
BASE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.weixin.qq.com/cgi-bin"

def get(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.loads(r.read())

def post_json(url, data):
    req = urllib.request.Request(url, data=json.dumps(data, ensure_ascii=False).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())

def upload(url, path):
    boundary = uuid.uuid4().hex
    ctype = mimetypes.guess_type(path)[0] or "image/png"
    with open(path, "rb") as f:
        content = f.read()
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"media\"; "
            f"filename=\"{os.path.basename(path)}\"\r\nContent-Type: {ctype}\r\n\r\n").encode() \
           + content + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(url, data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())

tok = get(f"{API}/token?grant_type=client_credential&appid={APPID}&secret={SECRET}")
if "access_token" not in tok:
    sys.exit(f"获取 token 失败: {tok}（多半是 IP 白名单没加本机公网 IP）")
token = tok["access_token"]
print("token OK")

# 封面 -> 永久素材
cover = upload(f"{API}/material/add_material?access_token={token}&type=image",
               os.path.join(BASE, "cover.webp"))
if "media_id" not in cover:
    sys.exit(f"封面上传失败: {cover}")
print("封面 OK", cover["media_id"])

# 正文图 -> 图床
html = open(os.path.join(BASE, "body.html"), encoding="utf-8").read()
for name in ["hero"] + [f"fig{i}" for i in range(9)]:
    ext = "webp" if name == "hero" else "png"
    res = upload(f"{API}/media/uploadimg?access_token={token}",
                 os.path.join(BASE, f"{name}.{ext}"))
    if "url" not in res:
        sys.exit(f"{name} 上传失败: {res}")
    html = html.replace("{{" + name + "}}", res["url"])
    print(name, "OK")

article = {
    "title": "Claude Code、Codex、pi吵翻了天，Google这一招凭什么让弱模型狂飙11.5分？",
    "author": "资产即将过亿",
    "digest": "模型权重完全冻结、零外部标注，Google Research 的 Harness² 让弱模型 GLM-5 一步优化 +11.5 分反超 Gemini 3.5 Flash。它拆解了当下三大流派 harness 的共同死穴，并给出可照着造的最小骨架。",
    "content": html,
    "thumb_media_id": cover["media_id"],
    "need_open_comment": 1,
    "only_fans_can_comment": 0,
}
res = post_json(f"{API}/draft/add?access_token={token}", {"articles": [article]})
print("草稿结果:", res)
if "media_id" in res:
    print("✅ 已推送到草稿箱，去后台预览确认后群发")

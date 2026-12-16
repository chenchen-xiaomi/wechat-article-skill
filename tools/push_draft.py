#!/usr/bin/env python3
"""本地推送工具：从 GitHub 拉取最新版文章，推送到微信公众号草稿箱。

用法（在自己电脑上）:
  git clone https://github.com/chenchen-xiaomi/wechat-article-skill.git
  cd wechat-article-skill
  WECHAT_APPID=xxx WECHAT_SECRET=yyy python3 tools/push_draft.py harness2

之后每次：脚本自动 git pull 拉最新版，再推送指定文章。
凭证只从环境变量读，不落盘。需把本机公网 IP 加入公众号后台 IP 白名单。
文章目录约定: articles/<slug>/meta.json + body.html（图片用 {{名字}} 占位）+ assets/
"""
import json, mimetypes, os, subprocess, sys, urllib.request, uuid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.weixin.qq.com/cgi-bin"
APPID, SECRET = os.environ.get("WECHAT_APPID"), os.environ.get("WECHAT_SECRET")
if not APPID or not SECRET:
    sys.exit("请设置环境变量 WECHAT_APPID 和 WECHAT_SECRET")
slug = sys.argv[1] if len(sys.argv) > 1 else sys.exit("用法: push_draft.py <文章slug>")

# 1. 拉 GitHub 最新版
print("拉取 GitHub 最新版…")
subprocess.run(["git", "-C", ROOT, "pull", "--ff-only"], check=False)

art = os.path.join(ROOT, "articles", slug)
meta = json.load(open(os.path.join(art, "meta.json"), encoding="utf-8"))
html = open(os.path.join(art, "body.html"), encoding="utf-8").read()

# 2. 推送前自检（草稿接口硬上限）
assert len(meta["title"]) <= 32, f"标题{len(meta['title'])}字，超32上限"
assert len(meta["digest"]) <= 120, f"摘要{len(meta['digest'])}字，超120上限"
assert len(html) + len(meta["images"]) * 80 < 20000, "正文HTML超20000字符上限"
print("自检通过：标题/摘要/正文长度合规")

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
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"media\"; "
            f"filename=\"{os.path.basename(path)}\"\r\nContent-Type: {ctype}\r\n\r\n").encode() \
           + open(path, "rb").read() + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(url, data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read())

# 3. 取 token
tok = get(f"{API}/token?grant_type=client_credential&appid={APPID}&secret={SECRET}")
if "access_token" not in tok:
    sys.exit(f"获取 token 失败: {tok}（多半是 IP 白名单没加本机公网 IP）")
token = tok["access_token"]; print("token OK")

# 4. 封面 -> 永久素材；正文图 -> 图床
cover = upload(f"{API}/material/add_material?access_token={token}&type=image",
               os.path.join(art, meta["cover"]))
if "media_id" not in cover:
    sys.exit(f"封面上传失败: {cover}")
print("封面 OK")
for name, rel in meta["images"].items():
    res = upload(f"{API}/media/uploadimg?access_token={token}", os.path.join(art, rel))
    if "url" not in res:
        sys.exit(f"{name} 上传失败: {res}")
    html = html.replace("{{" + name + "}}", res["url"])
    print(name, "OK")

# 5. 推草稿
res = post_json(f"{API}/draft/add?access_token={token}", {"articles": [{
    "title": meta["title"], "author": meta["author"], "digest": meta["digest"],
    "content": html, "thumb_media_id": cover["media_id"],
    "need_open_comment": 1, "only_fans_can_comment": 0}]})
print("草稿结果:", res)
if "media_id" in res:
    print("✅ 已推送到草稿箱，去后台预览确认后群发")

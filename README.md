# AI深思智汇 · 推文生产仓库

公众号「AI深思智汇」（作者：资产即将过亿）的推文全流程沉淀：写作方法 DNA、配图与封面设计、排版规范，以及每篇产出的正文与素材。

## 结构

- `skill/SKILL.md` — 推文技能：全流程、写作 DNA、配图/封面设计、排版规范、踩坑清单
- `articles/<slug>/` — 每篇文章：`article.md` 原稿、`typeset.html` 排版预览、`assets/` 封面/首图/配图（按正文顺序）
- `templates/` — 排版脚本等模板

## 文章索引

| 日期 | 标题 | 目录 |
|---|---|---|
| 2026-12-15 | Claude Code、Codex、pi吵翻了天，Google这一招凭什么让弱模型狂飙11.5分？ | `articles/harness2/` |

## 本地推送工具

在自己电脑上把 GitHub 最新版文章推到公众号草稿箱：

```bash
git clone https://github.com/chenchen-xiaomi/wechat-article-skill.git
cd wechat-article-skill
WECHAT_APPID=xxx WECHAT_SECRET=yyy python3 tools/push_draft.py harness2
```

脚本自动 `git pull` 拉最新版 → 自检标题/摘要/正文长度 → 上传封面与配图 → 推送草稿。需把本机公网 IP 加入公众号后台 IP 白名单；凭证只从环境变量读。

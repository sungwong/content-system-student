---
name: save-to-library
description: >
  抓取 URL 内容并存入素材库。
  当用户发来一个 URL 并说明内容类型（个人故事文、案例、金句、数据、理论框架、对标文章等），
  立即触发此 skill，不需要用户说"存素材库"这几个字——只要 URL + 类型说明同时出现就执行。
---

## 你要做的事

把用户给的 URL 抓下来，解析成干净的 Markdown，写入素材库对应目录。**全程不问确认、不做预览，4 步完成。**

---

## 第一步：加载配置

读取 `~/.baoyu-skills/save-to-library/config.md`，获取：
- `LIBRARY_BASE`：素材库根目录路径
- 各内容类型对应的子目录映射

如果配置文件不存在，提示用户先完成配置（见本文件末尾的「配置说明」）。

---

## 第二步：启动 web-access

必须加载 web-access skill，遵循其指引。微信公众号（mp.weixin.qq.com）直接走 CDP，不要尝试 WebFetch 或 Jina。

```bash
CLAUDE_SKILL_DIR="$(ls -d ~/.claude/skills/web-access 2>/dev/null || ls -d /usr/local/share/claude/skills/web-access 2>/dev/null)"
node "$CLAUDE_SKILL_DIR/scripts/check-deps.mjs"
```

---

## 第三步：抓取 → 存 /tmp

### 微信公众号

```bash
curl -s "http://localhost:3456/new?url=<URL>"
sleep 3 && curl -s "http://localhost:3456/info?target=<ID>"
curl -s -X POST "http://localhost:3456/eval?target=<ID>" -d '
(function() {
  const title = document.querySelector("#activity-name")?.innerText?.trim() || document.title;
  const author = document.querySelector("#js_name")?.innerText?.trim() || "";
  const date = document.querySelector("#publish_time")?.innerText?.trim() || "";
  const content = document.querySelector("#js_content");
  if (!content) return JSON.stringify({title, author, date, text: "no content"});
  const paras = Array.from(content.querySelectorAll("p, section"))
    .map(el => el.innerText?.trim())
    .filter(t => t && t.length > 5);
  const unique = [...new Set(paras)];
  return JSON.stringify({title, author, date, text: unique.join("\n\n")});
})()
' > /tmp/stl_raw.json
curl -s "http://localhost:3456/close?target=<ID>"
```

### 其他网站

用 web-access skill 的通用 CDP 流程抓取正文，结果同样存入 `/tmp/stl_raw.json`，格式保持 `{"title":"","author":"","date":"","text":""}` 即可。

---

## 第四步：解析 → 写入目标文件

```python
import json, os

with open('/tmp/stl_raw.json') as f:
    raw = json.load(f)

data = json.loads(raw['value']) if 'value' in raw else raw
title  = data.get('title', '未知标题').strip()
author = data.get('author', '').strip()
date   = data.get('date', '').strip()
text   = data.get('text', '').strip()

# 去重
lines = text.split('\n\n')
seen, clean = set(), []
for l in lines:
    s = l.strip()
    if s in seen and len(s) < 60:
        continue
    seen.add(s)
    clean.append(l)
text = '\n\n'.join(clean)

meta_parts = []
if author: meta_parts.append(f"**作者：** {author}")
if date:   meta_parts.append(f"**发布时间：** {date}")
meta_parts.append(f"**来源：** <URL>")
meta_line = "　".join(meta_parts)

content = f"# {title}\n\n{meta_line}\n\n---\n\n{text}\n"

os.makedirs(os.path.dirname('<TARGET_PATH>'), exist_ok=True)
with open('<TARGET_PATH>', 'w') as f:
    f.write(content)
print('done:', '<TARGET_PATH>')
```

目标路径从配置的 `LIBRARY_BASE` + 内容类型映射中计算。

---

## 完成后

一句话告知用户：存到哪个文件、标题是什么。不用复述全文内容。

---

## 配置说明

在 `~/.baoyu-skills/save-to-library/config.md` 中填入你的素材库路径：

```markdown
# save-to-library 配置

## 素材库根目录
LIBRARY_BASE: /你的路径/素材库

## 内容类型 → 目录映射
个人故事文: 对标库/个人故事文/
案例: 案例库/
金句: 金句库/
数据: 数据库/
理论框架: 核心概念库/
对标文章: 对标库/
```

文件名自动生成规则：`[作者]_[标题前20字].md`（作者有值时），或 `[标题前20字].md`。

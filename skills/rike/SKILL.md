---
name: rike
description: |
  系列写作助手（日课/专栏/连载等）。自动追踪编号、生成标准格式开头、创建规范文件名。
  触发方式：/rike、「写日课」「写今天的日课」「帮我写第X篇」「获取最新编号」
version: 1.1.0
---

# rike · 系列写作助手

## 第一步：加载配置

读取 `~/.baoyu-skills/rike/config.md`，获取：
- `SERIES_DIR`：系列文章存放路径
- `SERIES_NAME`：系列名称（如"日课"、"周记"、"专栏"）
- `AUTHOR`：作者名称
- `FILE_PATTERN`：文件命名规则
- `HEADER_FORMAT`：开头格式模板

如果配置文件不存在，提示用户先完成配置（见本文件末尾的「配置说明」）。

---

## 命令

### `/rike latest` — 获取最新编号

扫描 `SERIES_DIR` 目录下的文件，找出最大编号。

### `/rike next` — 获取下一个编号

最新编号 + 1。

### `/rike header <关键词>` — 生成标准开头

按照 `HEADER_FORMAT` 模板生成，填入当前日期、编号、关键词。

示例输出（默认模板）：
```
#日课 今天是2026-4-12，XX日课第388篇，关键词：付费。
```

### `/rike filename <关键词>` — 生成文件名

按照 `FILE_PATTERN` 模板生成规范文件名。

示例输出（默认模板）：
```
日课388-20260412-付费.md
```

### `/rike write <主题>` — 写一篇

执行完整写作流程：
1. 获取下一个编号
2. 生成标准开头
3. 根据主题写正文（遵守配置中的写作规范）
4. 检查 AI 味（可选：调用 humanizer-zh）
5. 保存到 SERIES_DIR

---

## 配置说明

在 `~/.baoyu-skills/rike/config.md` 中填入你的配置：

```markdown
# rike 配置

## 基础信息
SERIES_DIR: /你的路径/日课/
SERIES_NAME: 日课
AUTHOR: 你的名字

## 文件命名规则
FILE_PATTERN: {SERIES_NAME}{NUMBER}-{DATE}-{KEYWORD}.md

## 开头格式（{DATE} {NUMBER} {SERIES_NAME} {KEYWORD} 会被自动替换）
HEADER_FORMAT: "#{SERIES_NAME} 今天是{DATE}，{AUTHOR}{SERIES_NAME}第{NUMBER}篇，关键词：{KEYWORD}。"

## 写作规范（可选，写作时会遵守）
- 字数：500-1000字
- 风格：第一人称，像跟朋友聊天
- 结构：观察/问题 → 分析 → 经验 → 总结
- 禁忌：不用"不是…而是…"句式，不用破折号
```

---

## 实现脚本

skill 使用 Python 脚本实现编号管理和文件名生成。脚本路径：`rike.py`（与 SKILL.md 同目录）。

安装后在 Claude Code 中直接使用 `/rike` 命令即可。

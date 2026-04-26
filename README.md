# AI辅助内容创作系统 · 学员版

帮你用 Claude Code 建立一套可持续运转的内容生产系统。

---

## 这套系统包含什么

```
├── 方法论/
│   ├── 内容创作方法论手册.md   核心写作理念和方法
│   ├── 去AI味规则库.md         让内容更像真人写的规则
│   └── 事实核查.md             发布前检查清单
│
├── 写作流程/
│   ├── openclaw学员提示词.md           openclaw 版写作系统提示词
│   ├── openclaw建立文件系统提示词.md   用 openclaw 一键建立文件结构
│   └── 写作流程.md                     9步写作流程说明
│
├── skills/                     Claude Code 技能包
│   ├── write-article/          公众号文章写作流程
│   ├── wx-writing-toolkit/     公众号写作工具箱（定位/选题/开头/结构）
│   ├── wx-prompts/             微信生态常用提示词
│   ├── save-to-library/        素材沉淀技能
│   └── rike/                   日课写作技能
│
├── CLAUDE.md.template          Claude Code 配置文件模板
└── 学员安装提示词.md           一键安装引导（发给 Claude Code 执行）
```

---

## 快速开始

### 方式一：用 Claude Code（推荐）

1. 安装 [Claude Code](https://claude.ai/code)
2. 打开终端，进入你想建立内容系统的目录
3. 运行 `claude`，把 `学员安装提示词.md` 里的内容复制发给它
4. 它会问你几个问题，然后自动建好你的专属内容系统

安装完成后，把 `skills/` 目录里的技能安装到 Claude Code：

```bash
npx skills add ./skills/write-article
npx skills add ./skills/wx-writing-toolkit
npx skills add ./skills/wx-prompts
npx skills add ./skills/save-to-library
```

### 方式二：用 openclaw

把 `写作流程/openclaw学员提示词.md` 里的内容复制到 openclaw 的角色设定框保存，之后直接说「写文章：[主题]」即可。

---

## 第一步：填写你的写作风格

系统建好后，**优先填写 `06-品牌/写作风格.md`**。

这是整个系统的地基——AI 需要知道你是谁、你的语气是什么、哪些词你绝对不会用。不填这个，生成的内容就没有你的声音。

参考 `CLAUDE.md.template` 里的提示填写。

---

## 常用工作流命令

| 说这句话 | Claude Code 会做什么 |
|---------|-------------------|
| `记录选题` | 把想法格式化存入收件箱 |
| `深化选题：[主题]` | 检索素材库 → 生成草稿 |
| `生成标题` | 生成5个标题候选 |
| `优化开头` | 重写前150字 |
| `沉淀素材：[内容]` | 把好内容存入素材库 |
| `发布归档：[标题]` | 草稿归档到已发布 |

---

## 方法论文档

先读这三个文件，理解系统背后的逻辑：

1. `方法论/内容创作方法论手册.md` — 整套写作哲学和方法
2. `方法论/去AI味规则库.md` — 让内容去掉AI痕迹的具体规则
3. `方法论/事实核查.md` — 发布前必做检查

# 课程论文排版引擎

命令行 / 脚本形态，也可以直接交给任意 AI agent 使用。

> 想要双击即用的网页版：见配套仓库 [课程论文生成器](https://github.com/Loslm/lunwen-shengchengqi)。没有界面，全靠一个 Python 引擎 + 一个文本配置。

## 里面有什么

```
course-paper-engine/
├── paper_engine.py      # 排版引擎（唯一硬依赖：python-docx）
├── AGENT_HANDOFF.md     # ★ 给 AI agent 读的交接文档，丢进去就能干活
├── README.md            # 本文件
├── 规范/                # 学校的格式要求原文 + 整理版
│   ├── 论文要求.txt
│   ├── 论文要求2.txt
│   ├── 要求补充.txt
│   ├── 格式规范全文.md      # ← 上面三份的整理版，建议先读这个
│   └── 引擎使用手册.md
└── template/            # 空模板：content.md 骨架 + config.py 字段注释 + generate.py
```

## 30 秒跑通

```bash
pip install python-docx Pillow

# 用空模板试一次（会生成占位版 docx，验证环境没问题）
cd template
python generate.py
```

引擎是纯本地排版：不联网、不调模型、不需要 API Key。**它只负责把 content.md + config.py 排版成符合学校格式的 docx。**

## 怎么接进自己的流程

这是一条「内容 → 排版」的流水线，内容从哪来随便：

```
你的内容来源（AI 生成 / 自己写 / 老师给的范文）
        ↓  写成 content.md（7 章正文，图表用【表X-X】【图X-X】占位）
        ↓  写成 config.py（封面信息 + 表格数据 + 图题 + 参考文献 + 附录）
python generate.py
        ↓
    课程论文.docx（样式、页眉页脚、三线表、图注表注、目录域全部就位）
```

### 风格一：手动写

复制 `template/` 整个目录改名，改 `content.md` 和 `config.py`，跑 `python generate.py`。

### 风格二：让 AI agent 写（推荐）

把这个仓库整个目录（或至少 `paper_engine.py` + `AGENT_HANDOFF.md` + `规范/`）放到 agent 能读的地方，然后一句话：

> 读 `AGENT_HANDOFF.md`，按里面的规范给我写一门《云计算》的课程论文，
> 题目「基于 Kubernetes 的校园微服务部署平台设计与实现」，写到 `课程论文/云计算/` 下。

agent 需要产出三个文件（`content.md`、`config.py`、`generate.py`）再跑一次。`AGENT_HANDOFF.md`
里已经把字段、格式坑、验收清单都写死了，**agent 照着做基本一次过**。

如果你用的是 DeepSeek Harness / Claude Code 这类工具，直接把这段提示词和目录发给它即可，
不需要额外安装什么 skill。

### 风格三：接你自己的模型

`AGENT_HANDOFF.md` 末尾有「让模型直接吐 JSON」的提示词骨架，模型输出结构化数据 → 用
配套本地服务仓库的 `render.py` 里 `render_paper()` 一步转成 docx。这就是本地服务在干的事，
你想自己接程序的话直接复用那个函数。

## 目录契约（重要）

引擎不猜路径，一切靠 `config.py` 里的 `paper_dir` / `draw_dir`：

```
<课程名>/
├── content.md      # 正文（只写 7 章）
├── config.py       # 结构化配置
├── generate.py     # 三行入口
├── draw/           # 图片与 .drawio 源文件
└── <输出>.docx
```

`generate.py` 的标准写法：

```python
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # 找到 paper_engine
from paper_engine import build_paper
import config

HERE = os.path.dirname(os.path.abspath(__file__))
build_paper(config.get_config(), os.path.join(HERE, 'content.md'), os.path.join(HERE, '论文.docx'))
```

## content.md 的三条铁律

1. `# 1 引言` —— 井号后一个空格，编号和标题之间**一个空格**
2. 一个自然段一行，段之间空一行（连续非空行会被**无缝拼成一段**）
3. `【表3-1】`、`【图4-1】` 必须**独占一段**，且 config.py 里要有对应数据

不支持：加粗、斜体、列表、代码块、markdown 表格、表格/图片内嵌。这些用 config.py 表达。

## 排版规范（引擎已实现，不用你操心）

| 项目 | 规格 |
|---|---|
| 页眉 | 重庆工商大学派斯学院2023级<专业>专业本科期末课程设计（宋体五号居中） |
| 页脚 | 第X页(共X页)，封面/摘要/目录不计 |
| 正文 | 宋体小四，行距 22 磅，首行缩进 2 字符 |
| 标题 | 黑体，一/二/三级分别三号、四号、小四；标题里的数字和英文也用黑体 |
| 表格 | 三线表，表注在上，表后空一行 |
| 图 | 图注在下，图前空一行，居中 |
| 结构 | 封面(空页) → 摘要 → 目录(TOC 域) → 7 章正文 → 参考文献 → 致谢 → 附录 |

## 跑完必做三件事

1. **封面**：引擎留了一页空白，把学校封面模板贴进去（或者手打，就那几个字段）
2. **目录**：WPS/Word 里右键目录 → 更新域 → 更新整个目录。不做这步目录是空的
3. **红字/灰字占位**：出现 `[ 表X-X 数据未在 config.py 中定义 ]` 说明缺表格数据；
   灰字图位说明图片没画好（`draw/` 里会有同名 `.drawio` 模板，画完导出 PNG 覆盖）

## 排错

| 现象 | 原因 / 处理 |
|---|---|
| `ModuleNotFoundError: docx` | `pip install python-docx`（或用配套本地服务仓库里的启动脚本，会自动找带 docx 的 Python） |
| `ModuleNotFoundError: paper_engine` | `generate.py` 没把引擎目录加进 `sys.path`，见上面模板 |
| 目录报「错误！未找到目录项」 | 更新域即可；本引擎已修掉标题级别 bug，若仍报错说明文档被二次改写过 |
| 中文引号导致语法错 | 不要手写含中文引号的字符串去 `eval`，用 `repr` 或 JSON |
| 表格串行/空表 | `headers` 与每行 `rows` 长度要一致 |
| docx 打开报损坏 | 生成后**不要**再用 python-docx 二次改写，改 content.md/config.py 重跑 |

## 已知边界

- 封面是空白页，需要人工贴模板（一次性工作，做好一个可以复用）
- 目录页码依赖 WPS/Word 更新域，纯 Python 写不进去正确页码
- 图表不会自动画，只出占位和 `.drawio` 骨架
- 参考文献必须人工核验真实性（AI 容易编）

## 版本说明

本包内的 `paper_engine.py` 相比原版打了 2 个补丁，详见根目录 `CHANGELOG.md`：
`w:outlineLvl` 三处修正（0-based）+ 封面学校/年级可配置。默认参数下输出与原版一致。
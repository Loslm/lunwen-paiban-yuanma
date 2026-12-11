# AGENT_HANDOFF — 课程论文生成任务交接

> 给 AI agent 看的工作说明书。人类请读 `README.md`。
> 读完本文你应该能独立产出一篇符合重庆工商大学派斯学院工科格式的课程论文。

---

## 0. 你手上有什么

| 文件 | 作用 | 可否修改 |
|---|---|---|
| `paper_engine.py` | 排版引擎，把 content.md + config.py 变成 docx | **禁止修改**，改一处污染所有论文 |
| `规范/格式规范全文.md` | 学校格式要求的整理版 | 只读 |
| `规范/论文要求*.txt` | 老师原文要求 | 只读 |
| `template/` | 空模板：content.md 骨架 + config.py 全字段注释 + generate.py | 可复制 |

引擎**只做排版**，不联网、不调模型。内容由你（agent）产出。

---

## 1. 30 秒理解流水线

```
你写 content.md（7 章正文，图表用占位符）
你写 config.py  （封面信息 + 表格数据 + 图题 + 参考文献 + 附录）
        ↓  python generate.py
    课程论文.docx（格式全对）
        ↓  人工
  贴封面模板、更新目录域、画图
```

**分工原则**：文字和数据结构化给你，样式和 OOXML 交给引擎。**不要**自己写 python-docx 代码，
不要二次改写引擎产出的 docx。

---

## 2. 目录契约

每篇论文一个目录，命名 `<课程名目录>/`，放在用户指定位置：

```
<课程名>/
├── content.md      # 正文，只写 7 章
├── config.py       # 结构化配置（见 §4）
├── generate.py     # 入口，见 §5
├── draw/           # 图片（PNG）与 .drawio 源文件，由引擎创建
└── <论文题目>.docx  # 产物
```

---

## 3. content.md 写法（最容易出错的地方）

### 3.1 标题

```markdown
# 1 引言
## 3.1 功能需求分析
### 3.1.1 用户角色
#### 3.1.1.1 学生端
```

- 井号后**一个空格**，编号与标题之间**一个空格**（`# 1 引言` 而不是 `# 1引言`、`#1 引言`）
- 编号风格：一级 `1`、二级 `3.1`、三级 `3.1.1`
- 引擎按标题文本里的编号排序，编号错了目录就乱

### 3.2 段落

- 一个自然段 = 一行，段与段之间空一行
- **连续的非空行会被无分隔拼接成一段**，所以千万不要在段内换行
- 首行缩进、行距、字体由引擎处理，不要手动加空格

### 3.3 图表占位

```markdown
【表2-1】
【图4-1】
```

- 必须**独占一行**（前后各一个空行）
- id 用 `<章号>-<序号>`，如 `3-1`、`3-2`、`4-1`
- 正文里引用：`系统功能需求如表3-1所示。`

### 3.4 禁止使用

| 禁止 | 原因 | 替代 |
|---|---|---|
| `**加粗**` `*斜体*` | 引擎不解析，星号会留在正文里 | 不要加 |
| `- 列表` `1. 列表` | 会被当正文拼成一段 | 写成「（1）……（2）……」的段落 |
| ` ```代码块``` ` | 不支持 | 代码放进附录（config.py） |
| markdown 表格 | 不支持 | 数据放 config.py 的 `tables` |
| 图片链接 `![x](y)` | 不支持 | 用 `【图4-1】` 占位 |

### 3.5 七章骨架（章号标题固定，不要改）

```
1 引言                    背景、意义、国内外现状、本文工作、组织结构（600-900 字）
2 相关理论与技术概述        技术栈、框架、数据库、开发工具（600-900 字）
3 需求分析                 可行性、功能需求（配表）、非功能需求、用例（600-1200 字）
4 系统设计                 总体架构（配图）、功能模块、数据库设计（配表/ER 图）、
                          接口设计（800-1500 字）
5 系统实现                 环境搭建、关键模块实现（配截图位）、核心代码说明（1000-1800 字）
6 系统测试                 测试环境、方法、用例（配表）、结果分析（600-1000 字）
7 总结与展望               完成的工作、不足、改进方向（400-600 字）
```

总字数 6000-9000（不含表格）。每章都要有实质内容，不要写"本章将介绍……"这种空话。

---

## 4. config.py 契约

```python
# -*- coding: utf-8 -*-
import os
from paper_engine import (
    PaperConfig, TableData, FigureData, AppendixData,
)

PAPER_DIR = os.path.dirname(os.path.abspath(__file__))
DRAW_DIR = os.path.join(PAPER_DIR, 'draw')

TABLES = {
    '3-1': TableData(
        caption='系统功能需求清单',
        headers=['编号', '功能模块', '功能描述', '优先级'],
        rows=[
            ['F01', '用户注册登录', '学号+密码注册，支持找回密码', '高'],
            ['F02', '商品发布', '上传图片、填写价格与描述', '高'],
        ],
    ),
}

FIGURES = {
    '4-1': FigureData(caption='系统总体架构图', file='图4-1_系统总体架构图.png'),
}

REFERENCES = [
    '[1] 王珊, 萨师煊. 数据库系统概论[M]. 5版. 北京: 高等教育出版社, 2014: 88-120.',
    '[2] 李刚. 疯狂Java讲义[M]. 5版. 北京: 电子工业出版社, 2022: 45-60.',
]

ACKNOWLEDGMENTS = '感谢……（150-250 字，朴素具体）'

APPENDICES = [
    AppendixData(
        title='附录A 核心代码',
        content='def login():\n    pass',
        is_code=True,
    ),
]


def get_config():
    return PaperConfig(
        title='基于 Spring Boot 的校园二手交易平台设计与实现',
        author='姓名',
        major='软件工程',
        class_='2023级4班',
        instructor='指导教师姓名',
        header_text='',            # 留空自动生成：<学校><年级><专业>专业本科期末课程设计
        school='重庆工商大学派斯学院',
        grade='2023级',
        abstract_cn='……350-500 字……',
        keywords_cn='Spring Boot；Vue3；MySQL；二手交易',
        abstract_en='……150-220 words……',
        keywords_en='Spring Boot; Vue3; MySQL; Second-hand Trading',
        tables=TABLES,
        figures=FIGURES,
        references=REFERENCES,
        acknowledgments=ACKNOWLEDGMENTS,
        appendices=APPENDICES,
        paper_dir=PAPER_DIR,
        draw_dir=DRAW_DIR,
        output_name='论文.docx',
    )
```

### 字段速查

| 字段 | 类型 | 说明 |
|---|---|---|
| `title` | str | 封面题目，也会出现在摘要页顶部 |
| `author` / `major` / `class_` / `instructor` | str | 封面与摘要行 |
| `header_text` | str | 页眉文字，留空则 `{school}{grade}{major}专业本科期末课程设计` |
| `school` / `grade` | str | 默认 `重庆工商大学派斯学院` / `2023级` |
| `abstract_cn` / `keywords_cn` | str | 中文摘要 350-500 字；关键词用中文分号 `；` 分隔 |
| `abstract_en` / `keywords_en` | str | 英文摘要；关键词用英文分号 `;` 分隔 |
| `tables` | dict[str, TableData] | key 必须与 `【表X-X】` 一致 |
| `figures` | dict[str, FigureData] | `file` 是 `draw/` 下的文件名 |
| `references` | list[str] | 每条自带 `[n]` 前缀 |
| `appendices` | list[AppendixData] | 代码/长表/补充材料 |
| `paper_dir` / `draw_dir` | str | 绝对路径 |
| `output_name` | str | 只写文件名，输出到 `paper_dir` |

### 硬约束

- `TableData.headers` 长度必须等于每行 `rows` 的长度
- 表格 3-8 行数据最合适，超过 10 行建议拆表
- `figures` 的 `file` 对应 `draw/` 里的 PNG；缺失时引擎生成灰色占位 + `.drawio` 模板
- 参考文献 10-15 条，GB/T 7714；**不确定真实性的条目末尾加「（待核对）」**，让用户自己删
- 中文引号 `“”‘’` 在 Python 字符串里是合法字符，但**不要**把中文引号当英文引号用

---

## 5. generate.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# 引擎所在目录：按实际位置调整（技术包根目录 / 上一层 / 任意 sys.path 可达处）
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

from paper_engine import build_paper
import config

build_paper(
    config.get_config(),
    os.path.join(HERE, 'content.md'),
    os.path.join(HERE, '论文.docx'),
)
```

运行：`python generate.py`

引擎会打印 WARN 列表，**必须处理完再交付**。

---

## 6. 验收清单（交付前逐条打勾）

- [ ] `python generate.py` 跑完，无 WARN
- [ ] 7 个一级标题顺序正确：1 引言 → 2 相关理论 → 3 需求分析 → 4 系统设计 → 5 系统实现 → 6 系统测试 → 7 总结
- [ ] 正文里每个 `【表X-X】` 都变成了真实三线表（没有红字占位）
- [ ] 正文里每个 `【图X-X】` 都有图题（没有灰字占位；图需人工补）
- [ ] 表注在表格上方，图注在图下方
- [ ] 中文摘要 350-500 字，有英文摘要
- [ ] 参考文献 10-15 条，格式统一
- [ ] 页眉、页脚符合规范（引擎自动）
- [ ] 打开 docx 检查：封面空页、目录页存在（需更新域）
- [ ] 字数统计 ≥ 6000（不含表格）

---

## 7. 已知限制（必须如实告知用户）

1. **封面是空白页**：需要人工把学校封面模板贴进去，或手填字段。一次性工作。
2. **目录是 TOC 域**：WPS/Word 里右键 → 更新域 → 更新整个目录，否则目录空/报错。
4. **图不会自动生成**：只产出占位与 `.drawio` 模板，需要人画或截图。
5. **参考文献可能不真实**：AI 生成的文献有编造风险，必须逐条核验。
6. **不要用 python-docx 二次改写产出的 docx**：容易破坏域和样式，改 content.md/config.py 重跑。

---

## 8. 排错表

| 现象 | 处理 |
|---|---|
| `ModuleNotFoundError: No module named 'docx'` | `pip install python-docx`；Windows 上注意 `python` 可能是应用商店 shim，用 `py -3` 或完整路径 |
| `ModuleNotFoundError: paper_engine` | `generate.py` 的 `sys.path.insert` 没指对，见 §5 |
| 表格显示 `[ 表X-X 数据未在 config.py 中定义 ]`（红字） | `tables` 里缺这个 key，或 id 拼错 |
| 段落粘成一大坨 | content.md 里段内换行了，改成一行一段 |
| 标题没进目录 | 标题格式不是 `# 1 引言`，或用了 `#1 引言` |
| 中文乱码 | 所有文件存 UTF-8；Windows 控制台加 `sys.stdout.reconfigure(encoding='utf-8')` |
| 生成 .docx 打开报损坏 | 生成后被二次改写过；删掉重新 `python generate.py` |

---

## 9. 让模型直接产出结构化数据（可选路径）

如果你的宿主有模型能力，可以跳过手写 content.md，让模型输出 JSON，再用
`02-本地服务/render.py` 的 `render_paper(spec, workdir)` 一步出 docx。

JSON 结构：

```json
{
  "meta": {"title": "…", "author": "…", "major": "软件工程", "class": "2023级4班",
            "instructor": "…", "school": "重庆工商大学派斯学院", "grade": "2023级"},
  "abstract": {"cn": "…", "keywords_cn": "…", "en": "…", "keywords_en": "…"},
  "body_md": "# 1 引言\n\n……\n\n【表2-1】\n\n……",
  "tables": {"2-1": {"caption": "…", "headers": ["…"], "rows": [["…"]]}},
  "figures": {"4-1": {"caption": "…", "file": "图4-1_….png"}},
  "references": ["[1] …"],
  "acknowledgments": "…",
  "appendices": [{"title": "附录A 核心代码", "content": "…", "is_code": true}]
}
```

`02-本地服务/llm.py` 里有现成的两段式提示词（先规划、再写正文），可直接复用或改。

---

## 10. 规范摘要（引擎已实现，供你写作时对齐）

- 页眉：重庆工商大学派斯学院2023级<专业>专业本科期末课程设计（宋体五号居中）
- 页脚：第X页(共X页)，封面/摘要/目录不计页码
- 正文：宋体小四，行距 22 磅，首行缩进 2 字符
- 标题：黑体；一级三号、二级四号、三级小四；标题中的数字和英文也是黑体
- 表格：三线表，表注在上，表后空一行
- 图：图注在下，图前空一行，居中
- 文档结构：封面 → 摘要 → 目录 → 正文 → 参考文献 → 致谢 → 附录

---

**最后一条**：交付时把「需要人工做的三件事」（贴封面、更新目录、补图/核验参考文献）明确写给用户，
不要假装全自动。
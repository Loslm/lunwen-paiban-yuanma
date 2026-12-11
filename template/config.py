"""
课程论文配置模板（把下面每个字段换成你的内容，然后跑 python generate.py）
"""
import os
import sys

# template/ 在 01-技术包/ 下，引擎同在 01-技术包/
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from paper_engine import PaperConfig, TableData, FigureData, AppendixData  # noqa: E402

PAPER_DIR = os.path.dirname(os.path.abspath(__file__))


def get_config():
    return PaperConfig(
        # ── 基本信息 ────────────────────────────────────────────────
        title='论文题目（不超过 25 字，不要写「的」开头）',
        author='你的姓名',
        major='你的专业',
        class_='你的班级',
        instructor='指导教师姓名',
        school='你的学校全称',
        grade='你的年级，如 2023级',

        # ── 中英文摘要与关键词 ──────────────────────────────────────
        abstract_cn=(
            '（200～300 字，说明研究背景、做了什么、用了什么方法、得到什么结果。）'
        ),
        keywords_cn='关键词1；关键词2；关键词3',
        abstract_en='(200-300 words in English.)',
        keywords_en='keyword1; keyword2; keyword3',

        # ── 表格：键是「章-序号」，正文里用【表2-1】引用 ─────────────
        tables={
            # '2-1': TableData(
            #     caption='表2-1 技术对比',
            #     headers=['方案', '优点', '缺点'],
            #     rows=[['方案A', '优点', '缺点'], ['方案B', '优点', '缺点']],
            # ),
        },

        # ── 图片：键是「章-序号」，图片文件放 draw/ ──────────────────
        figures={
            # '4-1': FigureData(caption='图4-1 系统总体架构', file='系统架构图.png'),
        },

        # ── 参考文献（GB/T 7714，10～15 条，逐条核对真实性）──────────
        references=[
            '作者. 文献题目[J]. 期刊名, 年份, 卷(期): 页码.',
        ],

        acknowledgments='（致谢，写帮助过你的人与事。）',

        # ── 附录（可选）────────────────────────────────────────────
        appendices=[
            # AppendixData(title='附录A 核心代码', body_text='以下是关键模块代码：',
            #              content='print("hello")', is_code=True),
        ],
    )
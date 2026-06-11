import os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH


def parse_resume(filepath: str) -> dict:
    """
    解析 Word 简历，提取段落内容和结构信息。
    返回包含原始文本和段落列表的字典。
    """
    doc = Document(filepath)
    paragraphs = []
    full_text_lines = []

    for para in doc.paragraphs:
        text = para.text.strip()
        style_name = para.style.name if para.style else "Normal"
        paragraphs.append({
            "text": text,
            "style": style_name,
            "is_empty": len(text) == 0,
        })
        if text:
            full_text_lines.append(text)

    # 提取表格内容（有些简历用表格布局）
    for table in doc.tables:
        for row in table.rows:
            row_texts = [cell.text.strip() for cell in row.cells if cell.text.strip()]
            if row_texts:
                full_text_lines.append(" | ".join(row_texts))

    return {
        "paragraphs": paragraphs,
        "full_text": "\n".join(full_text_lines),
    }


def build_resume_docx(optimized_text: str, output_path: str) -> str:
    """
    根据优化后的 Markdown 格式文本生成新的 Word 文档。
    支持以下格式：
      # 标题（居中，大字号）
      ## 章节标题
      普通段落
      - 列表项
    """
    doc = Document()

    # 设置默认字体
    style = doc.styles["Normal"]
    style.font.name = "微软雅黑"
    style.font.size = Pt(10.5)

    lines = optimized_text.strip().split("\n")

    for line in lines:
        line = line.rstrip()

        if line.startswith("# "):
            # 一级标题：姓名/主标题，居中
            content = line[2:].strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(content)
            run.bold = True
            run.font.size = Pt(18)
            run.font.name = "微软雅黑"

        elif line.startswith("## "):
            # 二级标题：章节名，如「工作经历」
            content = line[3:].strip()
            p = doc.add_paragraph()
            run = p.add_run(content)
            run.bold = True
            run.font.size = Pt(13)
            run.font.name = "微软雅黑"
            run.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)
            # 加下划线分隔线效果
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(2)

        elif line.startswith("### "):
            # 三级标题：公司名/职位
            content = line[4:].strip()
            p = doc.add_paragraph()
            run = p.add_run(content)
            run.bold = True
            run.font.size = Pt(11)
            run.font.name = "微软雅黑"

        elif line.startswith("- ") or line.startswith("* "):
            # 列表项
            content = line[2:].strip()
            p = doc.add_paragraph(style="List Bullet")
            run = p.add_run(content)
            run.font.name = "微软雅黑"
            run.font.size = Pt(10.5)

        elif line == "" or line == "---":
            # 空行
            if line != "---":
                doc.add_paragraph()

        else:
            # 普通段落
            p = doc.add_paragraph()
            run = p.add_run(line)
            run.font.name = "微软雅黑"
            run.font.size = Pt(10.5)

    doc.save(output_path)
    return output_path


def resume_text_to_html(optimized_text: str) -> str:
    """
    将优化后的 Markdown 格式文本转为 HTML，用于页面预览。
    """
    import re
    lines = optimized_text.strip().split("\n")
    html_parts = []

    for line in lines:
        line = line.rstrip()

        if line.startswith("# "):
            content = line[2:].strip()
            html_parts.append(f'<h1 class="resume-name">{content}</h1>')

        elif line.startswith("## "):
            content = line[3:].strip()
            html_parts.append(f'<h2 class="resume-section">{content}</h2>')

        elif line.startswith("### "):
            content = line[4:].strip()
            html_parts.append(f'<h3 class="resume-subsection">{content}</h3>')

        elif line.startswith("- ") or line.startswith("* "):
            content = line[2:].strip()
            # 支持 **加粗**
            content = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', content)
            html_parts.append(f'<li>{content}</li>')

        elif line == "---":
            html_parts.append('<hr>')

        elif line == "":
            html_parts.append('<br>')

        else:
            content = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', line)
            html_parts.append(f'<p>{content}</p>')

    return "\n".join(html_parts)

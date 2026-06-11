import base64
import anthropic

SYSTEM_PROMPT = """你是一位专业的简历优化顾问，擅长根据具体岗位描述对简历进行针对性优化。

你的任务：
1. 仔细阅读候选人的原始简历和目标岗位描述
2. 在不编造任何不实信息的前提下，对简历进行优化：
   - 调整措辞，使用与岗位描述匹配的关键词
   - 重新组织内容的优先级，把最相关的经历放在前面
   - 强化与岗位要求高度吻合的技能和成就
   - 弱化或简化与岗位关联度低的内容
   - 用更有力的动词和量化数据描述成就

输出格式要求（严格遵守 Markdown 格式）：
- 用 `# 姓名` 作为文档开头
- 用 `## 章节名` 标记每个章节（如：个人信息、教育背景、工作经历、项目经历、技能）
- 用 `### 子标题` 标记每段经历的公司/学校/项目名
- 用 `- ` 开头的列表描述具体内容
- 普通信息直接写段落

只输出优化后的简历内容，不要加任何额外解释或前言。"""


def optimize_resume(resume_text: str, job_description: str) -> str:
    """
    调用 Claude API，根据岗位描述优化简历。
    返回 Markdown 格式的优化后简历文本。
    """
    client = anthropic.Anthropic()

    user_message = f"""## 原始简历内容

{resume_text}

---

## 目标岗位描述

{job_description}

---

请根据以上岗位描述，对简历进行针对性优化，输出优化后的完整简历。"""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": user_message}
        ],
    )

    return message.content[0].text


def extract_jd_from_image(image_data: bytes, media_type: str) -> str:
    """使用 Claude Vision 从图片中提取 JD 文字。"""
    client = anthropic.Anthropic()
    image_b64 = base64.standard_b64encode(image_data).decode("utf-8")

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=2048,
        messages=[{
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": media_type,
                        "data": image_b64,
                    },
                },
                {
                    "type": "text",
                    "text": "请提取图片中的招聘职位描述文字内容，完整保留岗位名称、职责描述、任职要求等信息，保持原有结构。只输出提取的文字内容，不要添加任何解释或前言。"
                }
            ],
        }],
    )
    return message.content[0].text


def extract_jd_from_url(url: str) -> str:
    """抓取招聘页面并提取 JD 内容。"""
    import requests
    from bs4 import BeautifulSoup

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    resp = requests.get(url, headers=headers, timeout=15)
    resp.raise_for_status()
    resp.encoding = resp.apparent_encoding

    soup = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header", "iframe", "noscript"]):
        tag.decompose()

    lines = [l.strip() for l in soup.get_text(separator="\n").split("\n") if l.strip()]
    clean_text = "\n".join(lines)

    # 内容过长时用 Claude 提炼核心 JD 部分
    if len(clean_text) > 4000:
        client = anthropic.Anthropic()
        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=2048,
            messages=[{
                "role": "user",
                "content": f"以下是从招聘网页提取的文字，请从中提取职位描述的核心内容（岗位名称、岗位职责、任职要求、薪资待遇等），去掉导航、广告等无关内容，只输出职位描述文本。\n\n{clean_text[:8000]}"
            }],
        )
        return message.content[0].text

    return clean_text

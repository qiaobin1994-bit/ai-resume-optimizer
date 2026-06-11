# AI 简历优化助手

输入你的简历和目标岗位 JD,让 Claude 帮你做针对性优化。本地运行的 Flask 小工具,数据不出你自己的电脑。

用自然语言和 Claude Code 协作搓出来的,没有手写多少代码。

## 功能

- **简历上传**:上传 .docx 简历,自动解析(支持表格布局)
- **JD 三种输入方式**:直接粘贴文字 / 上传招聘截图(Claude 识图提取) / 粘贴招聘页面链接(自动抓取提炼)
- **针对性优化**:按 JD 调整关键词、重排经历优先级、量化成就描述——只改措辞和结构,不编造经历
- **前后对比**:优化前后的简历并排预览
- **历史记录**:每次优化按岗位存档,随时回看
- **Word 导出**:一键下载排版好的 .docx

## 快速开始

需要 Python 3.10+ 和一个 [Anthropic API key](https://console.anthropic.com/)(按用量付费,优化一次简历大约几美分)。

```bash
# 1. 装依赖
pip install -r requirements.txt

# 2. 配置 API key:复制示例文件,填入你自己的 key
#    Windows: copy .env.example .env
#    macOS/Linux: cp .env.example .env
# 然后编辑 .env,把 your_api_key_here 换成你的 key

# 3. 启动
python app.py
```

浏览器打开 http://127.0.0.1:5000 即可使用。

> **Windows 注意**:用记事本另存 .env 时小心被存成 `.env.txt`,会导致读不到 key。
> 资源管理器开启"显示文件扩展名"确认一下。

## 配置说明

| 项 | 说明 |
|---|---|
| `ANTHROPIC_API_KEY` | 你的 Anthropic API key,放在 `.env` 文件里(已被 .gitignore 排除,不会被提交) |
| 模型 | 简历优化与识图用 `claude-opus-4-6`,网页 JD 提炼用 `claude-haiku-4-5`,可在 `optimizer.py` 里改 |

## 文件结构

```
app.py            # Flask 入口与路由
optimizer.py      # Claude API 调用(优化/识图/网页提炼)
resume_parser.py  # docx 解析与生成
gen_html.py       # 前端页面构建脚本(生成 templates/index.html)
templates/        # 前端页面
```

运行后自动生成 `uploads/`(你的简历)、`outputs/`(优化结果)、`history.json`(历史记录),都只存在本地,且已被 .gitignore 排除。

## 隐私

简历内容只发送给 Anthropic API 用于生成优化结果,不经过任何第三方服务器;所有文件保存在本机。

## License

MIT

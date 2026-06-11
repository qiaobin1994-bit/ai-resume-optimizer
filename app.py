import os
import uuid
import json
from datetime import datetime
from flask import Flask, request, jsonify, render_template, send_file
from dotenv import load_dotenv
from resume_parser import parse_resume, build_resume_docx, resume_text_to_html
from optimizer import optimize_resume, extract_jd_from_image, extract_jd_from_url

load_dotenv()

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024  # 20MB

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
OUTPUT_FOLDER = os.path.join(os.path.dirname(__file__), "outputs")
BASE_RESUME_PATH = os.path.join(UPLOAD_FOLDER, "base_resume.docx")
HISTORY_PATH = os.path.join(os.path.dirname(__file__), "history.json")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def load_history():
    if os.path.exists(HISTORY_PATH):
        try:
            with open(HISTORY_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def save_history(history):
    with open(HISTORY_PATH, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


@app.route("/")
def index():
    has_resume = os.path.exists(BASE_RESUME_PATH)
    history = [{"id": h["id"], "timestamp": h["timestamp"], "job_title": h["job_title"]} for h in load_history()]
    return render_template("index.html", has_resume=has_resume, history=history)


@app.route("/upload-resume", methods=["POST"])
def upload_resume():
    if "file" not in request.files:
        return jsonify({"error": "未收到文件"}), 400
    file = request.files["file"]
    if not file.filename:
        return jsonify({"error": "文件名为空"}), 400
    if not file.filename.endswith(".docx"):
        return jsonify({"error": "请上传 .docx 格式的文件"}), 400
    file.save(BASE_RESUME_PATH)
    try:
        parsed = parse_resume(BASE_RESUME_PATH)
        preview = parsed["full_text"][:300] + ("..." if len(parsed["full_text"]) > 300 else "")
        return jsonify({"success": True, "preview": preview})
    except Exception as e:
        return jsonify({"error": f"文件解析失败：{str(e)}"}), 500


@app.route("/extract-jd-image", methods=["POST"])
def extract_jd_image_route():
    if "file" not in request.files:
        return jsonify({"error": "未收到图片"}), 400
    file = request.files["file"]
    ext = os.path.splitext(file.filename or "")[1].lower()
    media_type_map = {
        ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".png": "image/png", ".webp": "image/webp", ".gif": "image/gif",
    }
    if ext not in media_type_map:
        return jsonify({"error": "请上传图片文件（jpg/png/webp）"}), 400
    try:
        jd_text = extract_jd_from_image(file.read(), media_type_map[ext])
        return jsonify({"success": True, "jd_text": jd_text})
    except Exception as e:
        return jsonify({"error": f"图片识别失败：{str(e)}"}), 500


@app.route("/extract-jd-url", methods=["POST"])
def extract_jd_url_route():
    data = request.get_json()
    if not data or not data.get("url", "").strip():
        return jsonify({"error": "URL 不能为空"}), 400
    try:
        jd_text = extract_jd_from_url(data["url"].strip())
        return jsonify({"success": True, "jd_text": jd_text})
    except Exception as e:
        return jsonify({"error": f"链接解析失败：{str(e)}"}), 500


@app.route("/optimize", methods=["POST"])
def optimize():
    if not os.path.exists(BASE_RESUME_PATH):
        return jsonify({"error": "请先上传基础简历"}), 400
    data = request.get_json()
    if not data or not data.get("job_description", "").strip():
        return jsonify({"error": "岗位描述不能为空"}), 400

    job_description = data["job_description"].strip()
    try:
        parsed = parse_resume(BASE_RESUME_PATH)
        resume_text = parsed["full_text"]
        optimized_text = optimize_resume(resume_text, job_description)

        file_token = str(uuid.uuid4())
        output_path = os.path.join(OUTPUT_FOLDER, f"{file_token}.docx")
        build_resume_docx(optimized_text, output_path)

        html_preview = resume_text_to_html(optimized_text)
        original_html = resume_text_to_html(resume_text)

        job_title = next((l.strip() for l in job_description.split("\n") if l.strip()), "未命名岗位")[:30]

        history = load_history()
        history_item = {
            "id": file_token,
            "timestamp": datetime.now().strftime("%m-%d %H:%M"),
            "job_title": job_title,
            "job_description": job_description,
            "html_preview": html_preview,
            "original_html": original_html,
            "download_token": file_token,
        }
        history.insert(0, history_item)
        save_history(history[:20])

        return jsonify({
            "success": True,
            "html_preview": html_preview,
            "original_html": original_html,
            "download_token": file_token,
            "history_item": {
                "id": history_item["id"],
                "timestamp": history_item["timestamp"],
                "job_title": history_item["job_title"],
            },
        })
    except Exception as e:
        return jsonify({"error": f"优化失败：{str(e)}"}), 500


@app.route("/history/<item_id>")
def get_history_item(item_id):
    item = next((h for h in load_history() if h["id"] == item_id), None)
    if not item:
        return jsonify({"error": "记录不存在"}), 404
    return jsonify(item)


@app.route("/download/<token>")
def download(token):
    try:
        uuid.UUID(token)
    except ValueError:
        return "无效的下载链接", 400
    output_path = os.path.join(OUTPUT_FOLDER, f"{token}.docx")
    if not os.path.exists(output_path):
        return "文件不存在或已过期", 404
    return send_file(
        output_path,
        as_attachment=True,
        download_name="优化后简历.docx",
        mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )


if __name__ == "__main__":
    app.run(debug=False, port=5000)

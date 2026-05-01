"""邮件发送器"""
import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
FROM_NAME = os.getenv("FROM_NAME", "来福4号").strip()
FROM_ADDRESS = os.getenv("SMTP_USER", "")


def encode_header(name: str, email: str) -> str:
    """RFC2047 编码中文发件人名称"""
    from email.header import Header
    return f"{Header(name, 'utf-8').encode()} <{email}>"


def send_birthday_email(to_email: str, subject: str, body_text: str, image_path: str = None) -> bool:
    """发送生日邮件，支持附件图片"""
    if not SMTP_USER or not SMTP_PASSWORD:
        print("⚠️  未配置 SMTP_USER / SMTP_PASSWORD，跳过发送（仅生成预览）")
        return False

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = encode_header(FROM_NAME, SMTP_USER)
    msg["To"] = to_email

    # 纯文本版本
    msg.attach(MIMEText(body_text, "plain", "utf-8"))

    # HTML 版本（图文并茂）
    html_content = build_html_card(subject, body_text, image_path)
    msg.attach(MIMEText(html_content, "html", "utf-8"))

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.ehlo()
            server.starttls()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.sendmail(SMTP_USER, to_email, msg.as_string())
        print(f"✅ 邮件已发送至 {to_email}")
        return True
    except Exception as e:
        print(f"❌ 发送失败 [{to_email}]：{e}")
        return False


def build_html_card(subject: str, body_text: str, image_path: str = None) -> str:
    """用 HTML 渲染生日贺卡（不含星座和 MBTI）"""
    lines = body_text.split("\n")

    # 提取温暖寄语
    warm_words = ""
    for i, line in enumerate(lines):
        if "【来自真心话】" in line and i + 1 < len(lines):
            warm_words = lines[i + 1]
            break

    # 从 subject 提取名字
    if "，" in subject:
        name = subject.split("，")[0].replace("🎂 ", "").strip()

    # 默认粉色主题
    accent = "#FF69B4"

    img_html = ""
    if image_path and Path(image_path).exists():
        import base64
        with open(image_path, "rb") as img_file:
            b64 = base64.b64encode(img_file.read()).decode()
            ext = Path(image_path).suffix.lstrip(".")
            img_html = f'<img src="data:image/{ext};base64,{b64}" width="400" style="border-radius:16px;margin:20px 0;" />'

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{ font-family: 'Helvetica Neue', Arial, sans-serif; background: #f9f0f5; margin: 0; padding: 20px; }}
  .card {{ max-width: 520px; margin: 0 auto; background: #fff; border-radius: 24px; overflow: hidden;
           box-shadow: 0 8px 32px rgba(0,0,0,0.12); }}
  .header {{ background: linear-gradient(135deg, {accent}, #ff9a9e);
             padding: 40px 30px; text-align: center; color: white; }}
  .header h1 {{ margin: 0; font-size: 28px; }}
  .header p {{ margin: 8px 0 0; opacity: 0.9; font-size: 16px; }}
  .body {{ padding: 30px; color: #333; }}
  .warm-note {{ background: linear-gradient(135deg, #fff5f5, #fff0f8);
                border-left: 4px solid {accent}; padding: 16px 20px;
                border-radius: 8px; font-size: 15px; line-height: 1.8; color: #555; margin: 20px 0; }}
  .footer {{ text-align: center; padding: 20px 30px 30px; color: #999; font-size: 13px; }}
  .emoji-row {{ font-size: 32px; text-align: center; margin: 10px 0; }}
</style>
</head>
<body>
<div class="card">
  <div class="header">
    <div class="emoji-row">🎂 🎉 🎁</div>
    <h1>{name}，生日快乐！</h1>
    <p>今天是你的主场</p>
  </div>
  <div class="body">
    {img_html}
    <div class="warm-note">{warm_words}</div>
    <p style="font-size:15px; line-height:1.8; color:#555;">
      愿你在新的一岁里，所有美好都围绕着你！<br/>
      今天是你的主场，尽情快乐！🥳
    </p>
  </div>
  <div class="footer">
    —— Crabclaw AI team<br/>
    <span style="opacity:0.6">由 OpenClaw 自动生成</span>
  </div>
</div>
</body>
</html>"""
    return html


if __name__ == "__main__":
    # 测试邮件发送
    send_birthday_email(
        "test@example.com",
        "🎂 Aaron，生日快乐！",
        "测试邮件内容",
    )

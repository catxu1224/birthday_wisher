# 🎂 自动生日祝福项目

当朋友生日那天，自动发送一封根据 MBTI + 星座定制的、图文并茂的生日贺卡邮件。

## 项目结构

```
birthday_wisher/
├── friends.json          # 朋友数据（姓名、邮箱、生日、MBTI、性别）
├── birthday_card.py      # 生成贺卡内容和 AI 配图 prompt
├── email_sender.py       # SMTP 发送邮件（支持 HTML 贺卡）
├── main.py               # 主程序（检查当天生日 → 触发发送）
├── zodiac.py             # 星座计算工具
└── .env.example          # SMTP 配置示例
```

## 配置步骤

### 1. 装依赖
```bash
pip install python-dotenv
```

### 2. 配置发件邮箱
```bash
cp .env.example .env
# 编辑 .env，填入 SMTP 配置
```

Gmail 需要生成「应用专用密码」：Google Account → 安全性 → 应用密码

### 3. 配置 cron（每天检查一次）
```bash
# 编辑 crontab
crontab -e

# 每天早上 8:00 自动检查并发送
0 8 * * * cd /home/gem/workspace/agent/workspace/birthday_wisher && python3 main.py >> logs/cron.log 2>&1
```

## 使用命令

```bash
# 预览今天是否有寿星（不发送）
python3 main.py --dry-run

# 测试发送（指定朋友姓名）
python3 main.py --test Aaron --dry-run   # 预览
python3 main.py --test Aaron            # 实际发送

# 手动触发今天生日的人
python3 main.py                          # 实际发送
```

## 朋友信息管理

直接编辑 `friends.json`，格式如下：
```json
{
  "name": "Aaron",
  "birthday": "01-05",
  "mbti": "ENTJ",
  "gender": "男",
  "email": "aafeng@deloittecn.com.cn"
}
```

## 邮件效果

- 中文纯文本 + 图文并茂 HTML 双版本
- 标题示例：`🎂 Aaron，31岁的生日快乐！`
- 内容包含：星座、MBTI 画像、专属祝福语、AI 配图 prompt
- AI 配图 prompt 可配合 Midjourney/DALL-E 生成专属贺卡图片

## 年龄说明

由于只保存了月日信息，年龄为估算值（基准年份 1995）。
如需准确年龄，可在 `friends.json` 中加入 `"year": 1995` 字段，然后修改 `birthday_card.py` 中的年龄计算逻辑。

#!/usr/bin/env python3
"""
生日祝福自动发送 · 主程序
每天由 cron 触发，检查当天生日并发送祝福

使用方式：
  python main.py                 # 检查并发送今天生日的祝福
  python main.py --dry-run       # 仅预览，不发送邮件
  python main.py --test <name>   # 测试发送：指定朋友姓名
"""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).parent

# 先加载 .env（email_sender 依赖这些变量，所以必须在 import 之前加载）
from dotenv import load_dotenv
load_dotenv(ROOT / ".env")

# 再导入依赖模块
from birthday_card import generate_birthday_content
from email_sender import send_birthday_email


def load_friends():
    with open(ROOT / "friends.json", "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(description="生日祝福自动发送")
    parser.add_argument("--dry-run", action="store_true", help="仅预览，不发送邮件")
    parser.add_argument("--test", type=str, help="测试发送：指定朋友姓名")
    args = parser.parse_args()

    friends = load_friends()
    today = datetime.now()

    print(f"🎂 Birthday Wisher · {today.strftime('%Y-%m-%d')} · 周{today.isoweekday()}\n")
    print(f"👥 共 {len(friends)} 位朋友已录入\n")

    if args.test:
        friend = next((f for f in friends if f["name"] == args.test), None)
        if not friend:
            print(f"❌ 未找到朋友：{args.test}")
            sys.exit(1)
        content = generate_birthday_content(friend)
        print(f"📋 预览 [{friend['name']}] 的贺卡：")
        print(f"   收件人：{content['email']}")
        print(f"   标题：{content['subject']}")
        print(f"   配图 prompt：{content['image_prompt']}\n")
        print(content["body"])
        if not args.dry_run:
            ok = send_birthday_email(
                content["email"],
                content["subject"],
                content["body"],
            )
            print(f"\n{'✅ 发送成功' if ok else '❌ 发送失败'}")
        return

    # 正常模式：检查今天生日的人
    birthdays_today = []
    for friend in friends:
        month, day = map(int, friend["birthday"].split("-"))
        if month == today.month and day == today.day:
            birthdays_today.append(friend)

    if not birthdays_today:
        print("✅ 今天没有人生日，安心休息～")
        return

    print(f"🎉 今日寿星共 {len(birthdays_today)} 人：")
    for f in birthdays_today:
        print(f"   · {f['name']} ({f['birthday']}) · {f['mbti']} · {f['email']}")
    print()

    for friend in birthdays_today:
        content = generate_birthday_content(friend)

        print(f"📤 处理中：{content['name']}")
        print(f"   收件人：{content['email']}")
        print(f"   标题：{content['subject']}")
        print(f"   星座：{content['zodiac']}  MBTI：{content['mbti']}")
        print(f"   配图 prompt：{content['image_prompt']}\n")
        print(content["body"])
        print()

        if args.dry_run:
            print("   [dry-run 模式，跳过实际发送]\n")
        else:
            ok = send_birthday_email(
                content["email"],
                content["subject"],
                content["body"],
            )
            print(f"   {'✅ 已发送' if ok else '❌ 发送失败'}\n")


if __name__ == "__main__":
    main()

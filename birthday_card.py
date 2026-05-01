"""生日贺卡内容生成器"""
import json
from zodiac import get_zodiac

# MBTI 性格画像（中文）
MBTI_PROFILES = {
    "ENTJ": {
        "trait": "天生的领导者，果断、有魅力、善于战略思考",
        "likes": "挑战、目标、掌控全局",
        "cardinal_trait": "指挥官的霸气与远见",
        "warm_words": "你那种说干就干的魄力，真的很迷人。新的一年，愿你继续披荆斩棘，想做的事全都实现！",
    },
    "ENFP": {
        "trait": "热情的追梦人，想象力丰富、充满激情、善于鼓舞他人",
        "likes": "灵感、可能性、自由表达",
        "cardinal_trait": "自由灵魂的热烈与创意",
        "warm_words": "有你在的地方就有火花！愿你的每一天都像今天一样闪闪发光，快乐常伴！",
    },
    "ESTJ": {
        "trait": "脚踏实地，负责任、诚信、擅长组织和执行",
        "likes": "秩序、效率、家人",
        "cardinal_trait": "守护者的可靠与担当",
        "warm_words": "你总是默默撑起一片天，辛苦了！今天是你的主场，愿所有美好都如期而至。",
    },
    "ISTP": {
        "trait": "冷静的观察者，动手能力强、善于分析、享受独处",
        "likes": "探索、逻辑、安静的空间",
        "cardinal_trait": "匠人的专注与从容",
        "warm_words": "话不多，但心里什么都懂。祝你在自己的节奏里，活成最喜欢的模样！",
    },
    "ESFJ": {
        "trait": "温暖的照顾者，热心、忠诚、善于社交",
        "likes": "和谐、人际、帮助别人",
        "cardinal_trait": "天使的温柔与陪伴",
        "warm_words": "你的温暖是身边人的宝藏。今天是你的主场，尽情被宠爱吧！",
    },
    "INFP": {
        "trait": "理想的艺术家，内敛、富有同理心、追求真实",
        "likes": "意义、创作、安静的独处",
        "cardinal_trait": "诗人的敏感与深情",
        "warm_words": "这个世界因为你的存在而多了一份柔软。祝你在热爱的一切里，找到属于自己的光。",
    },
    "ESTP": {
        "trait": "行动的冒险家，活力充沛、适应力强、热爱刺激",
        "likes": "冒险、社交、即时反馈",
        "cardinal_trait": "探险家的无畏与洒脱",
        "warm_words": "你总是活得那么带劲！愿你继续热烈地活着，每一天都值得庆祝！",
    },
    "ISTJ": {
        "trait": "责任的担当者，勤奋、可靠、注重细节",
        "likes": "传统、责任、稳定",
        "cardinal_trait": "支柱的沉稳与坚守",
        "warm_words": "有你在，一切都踏实。今天不用扛太多，好好享受属于你的一天！",
    },
}

# 星座特质关键词（用于画图 prompt）
ZODIAC_PROMPTS = {
    "水瓶座": "dreamy, futuristic, unique, celestial, purple tones",
    "双鱼座": "romantic, dreamy, ocean waves, soft pink, ethereal",
    "白羊座": "bold, energetic, red fire, dynamic, passionate",
    "金牛座": "serene, nature, soft green, golden, stable",
    "双子座": "curious, colorful, intellectual, playful, vibrant",
    "巨蟹座": "tender, moonlit, soft blue, nurturing, homey",
    "狮子座": "majestic, golden, radiant, confident, bold",
    "处女座": "clean, delicate, soft wheat, organized, pure",
    "天秤座": "elegant, balanced, pastel, harmony, artistic",
    "天蝎座": "mysterious, deep, dark blue, intense, magnetic",
    "射手座": "free, adventurous, open sky, bright, wanderer",
    "摩羯座": "disciplined, mountain, elegant brown, ambitious, resilient",
}

GENDER_ADDRESS = {
    "男": ["帅气", "男神", "阳光男孩", "硬核"],
    "女": ["甜美", "女神", "小仙女", "气质姐姐"],
}


def generate_birthday_content(friend: dict) -> dict:
    """生成完整的生日贺卡内容"""
    name = friend["name"]
    mbti = friend["mbti"]
    gender = friend["gender"]
    birthday = friend["birthday"]
    email = friend["email"]

    month, day = map(int, birthday.split("-"))
    zodiac = get_zodiac(month, day)
    mbti_info = MBTI_PROFILES.get(mbti, MBTI_PROFILES["ISTP"])

    gender_word = GENDER_ADDRESS.get(gender, GENDER_ADDRESS["女"])[0]

    # 构建邮件标题
    subject = f"🎂 {name}，生日快乐！"

    # 构建邮件正文（不显示星座和 MBTI）
    lines = [
        f"嗨，{name} 🎉",
        "",
        f"今天是 {month} 月 {day} 日——属于你的特别日子！",
        "",
        "【来自真心话】",
        mbti_info["warm_words"],
        "",
        f"愿你在新的一岁里，{mbti_info['likes']}，",
        "所有美好的事情都围绕着你！",
        "",
        "—— Crabclaw AI team",
    ]

    body = "\n".join(lines)

    # 构建 AI 画图 prompt
    zodiac_style = ZODIAC_PROMPTS.get(zodiac, "colorful, joyful, warm")
    gender_art = "male figure" if gender == "男" else "female figure"
    image_prompt = (
        f"A beautiful personalized birthday card illustration for someone named {name}, "
        f"{gender_art} with {gender_word} appearance, celebrating their birthday with {zodiac_style}, "
        f"festive atmosphere, warm lighting, cake and confetti, digital art, high quality, "
        f"style: vibrant celebratory illustration"
    )

    return {
        "name": name,
        "email": email,
        "birthday": birthday,
        "mbti": mbti,
        "zodiac": zodiac,
        "gender": gender,
        "subject": subject,
        "body": body,
        "image_prompt": image_prompt,
    }


if __name__ == "__main__":
    from datetime import datetime

    with open("friends.json", "r", encoding="utf-8") as f:
        friends = json.load(f)

    today = datetime.now()
    print(f"🗓️ 今天是 {today.month} 月 {today.day} 日\n")

    found = False
    for friend in friends:
        month, day = map(int, friend["birthday"].split("-"))
        if month == today.month and day == today.day:
            found = True
            content = generate_birthday_content(friend)
            print(f"🎂 找到寿星：{content['name']}")
            print(f"   星座：{content['zodiac']}")
            print(f"   邮箱：{content['email']}")
            print(f"   标题：{content['subject']}")
            print(f"   配图 prompt：{content['image_prompt']}")
            print()
            print(content["body"])
    if not found:
        print("今天没有寿星 ✅")

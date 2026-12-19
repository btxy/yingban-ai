"""AI 生成引擎。

设计：
1. 若配置了 LLM_API_URL / LLM_API_KEY（兼容 OpenAI 格式接口），优先调用真实大模型；
2. 任何异常（无 Key、网络失败、超时）自动降级到本地生成引擎；
3. 本地引擎基于规则与模板生成，保证演示任何情况不报错。
"""
import os
import random
import re

# ---------- 真实大模型调用（可选） ----------

LLM_API_URL = os.getenv("LLM_API_URL", "").strip()
LLM_API_KEY = os.getenv("LLM_API_KEY", "").strip()
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-3.5-turbo")


def call_real_llm(system: str, user: str, max_tokens: int = 500) -> str:
    """调用 OpenAI 兼容格式的大模型接口，失败抛异常由上层降级。"""
    if not (LLM_API_URL and LLM_API_KEY):
        raise RuntimeError("LLM not configured")
    import requests

    resp = requests.post(
        LLM_API_URL,
        headers={"Authorization": f"Bearer {LLM_API_KEY}"},
        json={
            "model": LLM_MODEL,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "max_tokens": max_tokens,
            "temperature": 0.7,
        },
        timeout=30,
    )
    resp.raise_for_status()
    data = resp.json()
    return data["choices"][0]["message"]["content"].strip()


def ai_generate(system: str, user: str, fallback: str) -> str:
    """优先真实 LLM，失败返回 fallback（本地生成结果）。"""
    try:
        return call_real_llm(system, user)
    except Exception:
        return fallback


# ---------- 本地生成引擎 ----------

SCENES = ["日常对话", "面试练习", "旅行英语", "校园生活", "商务英语"]


def _scene_prompt(scene: str) -> str:
    return {
        "面试练习": "Tell me about yourself and why you want this job.",
        "旅行英语": "Excuse me, how can I get to the train station?",
        "校园生活": "What courses are you taking this semester?",
        "商务英语": "Could you send me the meeting agenda by tomorrow?",
        "日常对话": "What do you usually do on weekends?",
    }.get(scene, "How are you today?")


def _chat_reply(scene: str, user_text: str) -> dict:
    """口语陪练：返回 AI 英文回复 + 学习反馈（语法/用词/句式）。"""
    # 简单关键词回复
    low = user_text.lower()
    if any(w in low for w in ["hello", "hi", "hey"]):
        reply = "Hello! Great to see you. What would you like to practice today?"
        feedback = "用词得当。打招呼还可以说 'Hi there!' 或 'Good morning!' 增加变化。"
    elif any(w in low for w in ["how are you", "how r u"]):
        reply = "I am doing well, thank you! How about you?"
        feedback = "句式正确。更口语的说法：'Pretty good, thanks!'"
    elif any(w in low for w in ["weather", "rain", "sunny"]):
        reply = "The weather is really nice today. It's sunny with a gentle breeze."
        feedback = "用词丰富：gentle breeze（微风）是很地道的搭配，可以继续积累这类搭配。"
    elif any(w in low for w in ["weekend", "weekends"]):
        reply = "On weekends I usually read books, exercise and hang out with friends."
        feedback = "并列结构（read / exercise / hang out）用得自然，注意动词形式保持一致。"
    elif any(w in low for w in ["study", "course", "school", "class"]):
        reply = "I am taking five courses this semester, and English is my favorite one."
        feedback = "句式正确。想表达更具体可以说 'I am majoring in computer science.'"
    elif any(w in low for w in ["job", "interview", "work"]):
        reply = "I believe I am a good fit for this role because I am careful and eager to learn."
        feedback = "表达自信得体。建议补充具体例子支撑，例如 'I led a team project last year.'"
    elif any(w in low for w in ["station", "train", "airport", "way"]):
        reply = "Go straight ahead and turn left at the second crossing. It takes about 10 minutes on foot."
        feedback = "指路表达清晰。'Go straight ahead'（直走）是高频口语，值得掌握。"
    elif any(w in low for w in ["food", "eat", "restaurant", "dinner"]):
        reply = "I really enjoy Chinese food, especially hot pot and dumplings."
        feedback = "especially（尤其是）使用恰当，能让表达更有层次。"
    elif "?" in user_text and len(user_text) < 40:
        reply = f"That is a good question. In my opinion, {user_text.strip('?')} matters a lot in daily life."
        feedback = "你尝试了提问，很好。反问句式可以加上 'What do you think?' 让对话继续。"
    else:
        reply = f"That sounds interesting! Could you tell me more about {user_text[:30]}?"
        feedback = "表达基本通顺。建议在句首使用连接词（Actually / Well / I think...）让口语更自然。"

    # 检测明显语法问题，给出针对性提示
    hint = ""
    if re.search(r"\bgo\b.*(yesterday|last|ago)", low):
        hint = "注意：谈到过去时间（yesterday/last/ago）时应使用过去式，例如 go -> went。"
    elif re.search(r"\bvery\s+(like|love|want)\b", low):
        hint = "注意：very 不能直接修饰动词，应说 like ... very much 或用 really like。"
    elif re.search(r"\b\w+ s\b", low) and len(low) > 20 and " " in user_text.strip():
        pass
    if hint:
        feedback = hint + " " + feedback

    return {"reply": reply, "feedback": feedback}


def chat_ai(scene: str, user_text: str) -> dict:
    """口语入口：真实 LLM 优先，本地兜底。"""
    local = _chat_reply(scene, user_text)
    if LLM_API_URL and LLM_API_KEY:
        system = (
            "You are an English speaking practice partner for a Chinese college student. "
            "Reply in English within 60 words, then give one short learning tip "
            "covering grammar, vocabulary or sentence patterns. Scene: " + scene
        )
        try:
            raw = call_real_llm(system, user_text)
            # 简单拆分回复与提示
            parts = re.split(r"\n+", raw.strip())
            reply = parts[0]
            feedback = " ".join(parts[1:]) if len(parts) > 1 else "表达自然，继续保持！"
            return {"reply": reply, "feedback": feedback}
        except Exception:
            pass
    return local


# ---------- 作文批改 ----------

def _essay_review(essay_type: str, content: str) -> dict:
    text = content.strip()
    words = re.findall(r"[A-Za-z']+", text)
    word_count = len(words)
    sentences = re.split(r"[.!?]+", text)
    sentences = [s for s in sentences if s.strip()]
    avg_len = round(word_count / max(len(sentences), 1), 1)

    # 启发式评分
    score = 70
    if word_count >= 80:
        score += 5
    if word_count >= 120:
        score += 5
    if avg_len >= 8:
        score += 5
    if re.search(r"\b(however|therefore|moreover|besides|firstly|finally|in my opinion)\b", text.lower()):
        score += 5
    if re.search(r"\b(very|good|bad|nice)\b", text.lower()):
        score -= 3
    if re.search(r"\b(go|want|like)\b.*\b(yesterday|last|ago)\b", text.lower()):
        score -= 3
    score = max(55, min(95, score))

    # 点评
    comments = []
    if word_count < 80:
        comments.append(f"全文共 {word_count} 词，篇幅偏短，建议扩展至 120 词以上，补充论据与细节。")
    else:
        comments.append(f"全文共 {word_count} 词，篇幅达标，结构基本完整。")
    if avg_len < 7:
        comments.append("句子偏短，建议使用连接词合并部分简单句，使表达更有层次。")
    else:
        comments.append("句子长度适中，阅读流畅。")
    if re.search(r"\b(however|therefore|moreover|besides|firstly|finally|in my opinion)\b", text.lower()):
        comments.append("逻辑连接词使用恰当，段落衔接自然。")
    else:
        comments.append("建议增加 however / therefore / in my opinion 等连接词，提升逻辑性。")
    if re.search(r"\b(very|good|bad|nice)\b", text.lower()):
        comments.append("部分用词较笼统（如 very / good），可替换为 more precise 的词，如 excellent / beneficial / pleasant。")

    # 词汇升级建议
    upgrades = [
        ("good", "excellent / beneficial"),
        ("very", "extremely / considerably"),
        ("bad", "harmful / unfavorable"),
        ("nice", "pleasant / delightful"),
        ("big", "significant / considerable"),
    ]
    tips = [f"{a} -> {b}" for a, b in upgrades if re.search(rf"\b{a}\b", text.lower())]
    upgrade_tip = "；".join(tips) if tips else "整体用词得当，可尝试使用 more advanced 词汇（如 beneficial、significant）进一步提升。"

    # 改写建议
    rewrite = _essay_rewrite(text)

    return {
        "score": score,
        "word_count": word_count,
        "comment": "\n".join(comments),
        "upgrade_tip": upgrade_tip,
        "rewrite": rewrite,
    }


def _essay_rewrite(text: str) -> str:
    s = re.sub(r"\bvery good\b", "excellent", text, flags=re.I)
    s = re.sub(r"\bgood\b", "beneficial", s, flags=re.I)
    s = re.sub(r"\bvery\b", "extremely", s, flags=re.I)
    s = re.sub(r"\bbad\b", "harmful", s, flags=re.I)
    s = re.sub(r"\bbig\b", "significant", s, flags=re.I)
    s = re.sub(r"\bnice\b", "pleasant", s, flags=re.I)
    if s.strip() == text.strip():
        s = text + "\n\nIn my opinion, this topic is worth further discussion, and it has a positive impact on our daily life."
    return s.strip()


def essay_review(essay_type: str, content: str) -> dict:
    local = _essay_review(essay_type, content)
    if LLM_API_URL and LLM_API_KEY:
        system = (
            "You are an experienced English writing tutor. Evaluate the essay: give a score (55-95), "
            "word count, 3 bullet comments in Chinese, vocabulary upgrade tips, and a rewritten improved version. "
            "Return as plain text with labels: score, comment, upgrade, rewrite."
        )
        try:
            raw = call_real_llm(system, content)
            result = {
                "score": local["score"],
                "word_count": local["word_count"],
                "comment": local["comment"],
                "upgrade_tip": local["upgrade_tip"],
                "rewrite": local["rewrite"],
                "raw": raw,
            }
            m = re.search(r"score[:\s]*(\d+)", raw, flags=re.I)
            if m:
                result["score"] = int(m.group(1))
            return result
        except Exception:
            pass
    return local


# ---------- 单词与长难句 ----------

# 词库主体来自 wordbank_data.py（1860+ 四六级/考研高频词，含释义、例句、音标），
# 这里保留少量许可项目以便向后兼容；两处合并后全局共用同一份词库。
from app.wordbank_data import WORD_BANK as _FULL_BANK, PHONETICS_EXTENDED as _FULL_PHONETICS

WORD_BANK = dict(_FULL_BANK)

SENTENCE_TOPICS = [
    ("长难句", "Although he was tired after a whole day of work, he still stayed up late to prepare for the exam, because he knew that this opportunity meant a lot to his future career.",
     "让步状语从句（Although）＋原因状语从句（because）＋宾语从句（that...）。主干：he stayed up late to prepare for the exam。翻译：虽然工作一整天后很疲惫，他仍然熬夜备考，因为他知道这个机会对他未来的职业意义重大。"),
    ("长难句", "The book that I borrowed from the library last week, which was recommended by my teacher, turned out to be extremely helpful for my research.",
     "定语从句（that...）＋非限定性定语从句（which...）。主干：The book turned out to be helpful。翻译：我上周从图书馆借的、老师推荐的那本书，对我的研究帮助极大。"),
    ("长难句", "What surprised me most was that he finished the whole project within only three days, working day and night without any complaint.",
     "主语从句（What...）＋表语从句（that...）＋伴随状语（working...）。主干：What surprised me was that he finished the project。翻译：最让我惊讶的是，他仅用三天就完成了整个项目，日夜工作毫无怨言。"),
    ("长难句", "To improve your spoken English, it is suggested that you practice with native speakers as often as possible, since imitation is the key to fluent pronunciation.",
     "目的状语（To improve...）＋主语从句（it is suggested that...）＋原因状语（since...）。翻译：为了提高口语，建议你尽可能多地和母语者练习，因为模仿是流利发音的关键。"),
]

READING_PASSAGES = [
    {
        "title": "The Benefits of Regular Exercise",
        "passage": (
            "Regular exercise is one of the most effective ways to stay healthy. Studies show that people who exercise "
            "at least three times a week have lower risks of heart disease and obesity. Besides physical benefits, exercise "
            "also helps reduce stress and improve sleep quality. Many experts suggest that teenagers should spend at least "
            "one hour doing physical activities every day. In conclusion, making exercise a habit brings long-term benefits "
            "to both body and mind."
        ),
        "questions": [
            {"q": "How often should people exercise according to the passage?", "options": ["Once a month", "At least three times a week", "Only on weekends", "Every morning"], "answer": 1},
            {"q": "Which of the following is NOT mentioned as a benefit of exercise?", "options": ["Reducing stress", "Improving sleep quality", "Increasing income", "Lowering risks of heart disease"], "answer": 2},
            {"q": "What is the main idea of the passage?", "options": ["The importance of healthy food", "The benefits of regular exercise", "How to lose weight", "The dangers of over-exercise"], "answer": 1},
        ],
    },
    {
        "title": "A Day in the Life of a College Student",
        "passage": (
            "Li Ming is a sophomore majoring in computer science. He usually gets up at seven, has breakfast quickly, "
            "and rides his bike to the library before classes begin. In the morning, he attends three lectures. After lunch, "
            "he often spends two hours in the lab working on his programming project. In the evening, he reviews his notes "
            "and reads English articles for half an hour. Before going to bed, he makes a plan for the next day. Li Ming "
            "believes that a well-organized schedule makes his college life efficient and colorful."
        ),
        "questions": [
            {"q": "What does Li Ming major in?", "options": ["English", "Mathematics", "Computer science", "Physics"], "answer": 2},
            {"q": "What does Li Ming do after lunch?", "options": ["Take a nap", "Work in the lab", "Go shopping", "Play basketball"], "answer": 1},
            {"q": "What can we infer about Li Ming?", "options": ["He is lazy", "He is well-organized", "He dislikes studying", "He never makes plans"], "answer": 1},
        ],
    },
]


def word_explain(word: str) -> dict:
    w = word.strip().lower()
    if w in WORD_BANK:
        meaning, example = WORD_BANK[w]
        return {"word": w, "meaning": meaning, "example": example}
    # 未收录词：规则生成
    meaning = f"（未收录词）该词常见于英语学习材料，建议结合例句记忆。"
    example = f"'{w}' is a useful word. Try to use it in a sentence of your own."
    return {"word": w, "meaning": meaning, "example": example}


def sentence_analyze(text: str = "") -> dict:
    if text.strip():
        return {
            "sentence": text.strip(),
            "analysis": "句子结构：主干 + 修饰成分。建议先找谓语动词确定主干，再逐层分析从句与修饰语。"
                       "翻译：结合上下文理解。",
        }
    item = random.choice(SENTENCE_TOPICS)
    return {"sentence": item[1], "analysis": item[2]}


def reading_generate() -> dict:
    item = random.choice(READING_PASSAGES)
    return {
        "title": item["title"],
        "passage": item["passage"],
        "questions": item["questions"],
    }


def practice_word() -> dict:
    """单词训练题：给出例句挖空，让学生填词。"""
    w, (meaning, example) = random.choice(list(WORD_BANK.items()))
    blank = re.sub(rf"\b{w}\b", "____", example, count=1, flags=re.I)
    return {"word": w, "meaning": meaning, "sentence": blank, "answer": w}


def practice_translate() -> dict:
    """翻译训练题。"""
    pairs = [
        ("学英语需要坚持和耐心。", "Learning English requires persistence and patience."),
        ("我每天晚上都会读半小时英语。", "I read English for half an hour every evening."),
        ("多和外国人交流能提高口语水平。", "Communicating more with foreigners can improve your spoken English."),
        ("这篇作文写得很好，结构也很清晰。", "This essay is well written and its structure is clear."),
    ]
    cn, en = random.choice(pairs)
    return {"question": f"请将下列句子翻译成英文：{cn}", "answer": en}


def essay_types():
    return ["议论文", "记叙文", "说明文", "应用文（书信）"]


# ============================================================
# 创新功能：识图背单词 / 单词游戏 / 智能复习
# ============================================================

# 常见英语停用词，识图提取时过滤，避免把 the / of 等当作生词
STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "of", "to", "in", "on", "at", "for", "with",
    "is", "are", "was", "were", "be", "been", "it", "its", "this", "that", "these",
    "those", "i", "you", "he", "she", "we", "they", "my", "your", "his", "her", "our",
    "their", "me", "him", "us", "them", "do", "does", "did", "have", "has", "had",
    "not", "no", "so", "if", "from", "by", "as", "into", "about", "can", "will",
    "would", "should", "could", "may", "might", "must", "there", "here", "what",
    "which", "who", "when", "where", "how", "why", "all", "any", "some", "more",
    "most", "very", "just", "than", "then", "also", "one", "two", "three", "up",
    "down", "out", "over", "under", "again", "still", "only", "even", "much", "many",
}

# 音标表：直接复用扩容词库的全量音标（未收录词返回空串由前端降级处理）
PHONETICS = dict(_FULL_PHONETICS)


def extract_words_from_text(text: str, limit: int = 12) -> list:
    """从 OCR/用户粘贴的文本中抽取候选英语单词。

    策略：
    1. 正则切词并归一化；
    2. 过滤停用词与过短词；
    3. 优先返回词库内已收录词（带释义/例句），再补充文本中的高频生词。
    """
    raw = re.findall(r"[A-Za-z][A-Za-z'-]{2,}", text or "")
    freq = {}
    for w in raw:
        lw = w.lower().strip("'-")
        if len(lw) < 3 or lw in STOP_WORDS:
            continue
        freq[lw] = freq.get(lw, 0) + 1

    # 词库内词优先
    in_bank = [w for w in freq if w in WORD_BANK]
    others = sorted((w for w in freq if w not in WORD_BANK), key=lambda w: -freq[w])
    ordered = in_bank + others

    result = []
    for w in ordered[:limit]:
        if w in WORD_BANK:
            meaning, example = WORD_BANK[w]
        else:
            meaning = "（识别生词）建议结合原句语境记忆，可点击编辑补充释义。"
            example = ""
        result.append({
            "word": w,
            "meaning": meaning,
            "example": example,
            "phonetic": PHONETICS.get(w, ""),
            "count": freq[w],
            "in_bank": w in WORD_BANK,
        })
    return result


def game_question(game_type: str, exclude: list = None) -> dict:
    """生成单词游戏题目。

    game_type:
      - choice   : 给出中文释义，四选一选英文单词（听音选词的数据基础）
      - reverse  : 给出英文单词，四选一选中文释义
      - spell    : 打乱字母拼写单词
    """
    exclude = set(exclude or [])
    pool = [(w, v[0], v[1]) for w, v in WORD_BANK.items() if w not in exclude]
    if not pool:
        pool = list((w, v[0], v[1]) for w, v in WORD_BANK.items())

    word, meaning, example = random.choice(pool)
    distractors = random.sample(
        [w for w, _, _ in pool if w != word], min(3, len(pool) - 1)
    )

    if game_type == "reverse":
        options = [meaning] + [WORD_BANK[d][0] for d in distractors]
        random.shuffle(options)
        return {
            "type": game_type, "prompt": f"单词 “{word}” 的意思是？",
            "options": options, "answer": meaning, "word": word,
            "phonetic": PHONETICS.get(word, ""),
        }
    if game_type == "spell":
        letters = list(word)
        random.shuffle(letters)
        return {
            "type": game_type, "prompt": f"请拼出意思是“{meaning}”的单词",
            "letters": letters, "answer": word, "meaning": meaning,
            "phonetic": PHONETICS.get(word, ""),
        }
    # 默认 choice
    options = [word] + distractors
    random.shuffle(options)
    return {
        "type": "choice", "prompt": f"“{meaning}” 对应的英文单词是？",
        "options": options, "answer": word, "meaning": meaning,
        "phonetic": PHONETICS.get(word, ""),
    }


def review_intervals():
    """艾宾浩斯记忆间隔（天）：1 / 2 / 4 / 7 / 15。"""
    return [1, 2, 4, 7, 15]


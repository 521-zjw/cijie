#!/usr/bin/env python3
"""Build the shipped 词阶 lexicon from open sources.

Cached downloads (data-src/cache, or files already in /tmp/lexicon-src):
  ECDICT CSV          MIT, skywind3000/ECDICT
  ipa-dict en_UK/US   MIT, open-dict-data/ipa-dict
  Princeton WordNet   WordNet 3.0 licence, via NLTK

Local inputs:
  data-src/awl_headwords.txt     Coxhead AWL headwords
  scripts/listening_lexicon.py   original listening-answer list
  scripts/handmade_sentences.py  original sentences for closed-class words

No Cambridge items, no Wang Lu corpus, no textbook dumps.
Writes public/data/manifest.json, index.json and chunks/*.json.
"""

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import sys
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get("LEXICON_CACHE", ROOT / "data-src" / "cache"))
EXTRA = Path("/tmp/lexicon-src")
OUT = ROOT / "public" / "data"
CHUNK = 350

csv.field_size_limit(10_000_000)

WORD_RE = re.compile(r"^[A-Za-z](?:[A-Za-z'-]*[A-Za-z])?$")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
POS_RE = re.compile(r"^([A-Za-z]+)\.\s*(.*)$")
TOKEN_RE = re.compile(r"[A-Za-z]+(?:['-][A-Za-z]+)*")
BANNED = ("cambridge ielts", "王陆", "雅思真题", "answer key")

EXAM = {"zk", "gk", "cet4", "cet6", "ky", "toefl", "ielts", "gre"}
FORCE = {"an"}
RANK_OVERRIDE = {"i": 10, "an": 6, "are": 28, "am": 86}

DISPLAY = {
    "i": "I",
    "tv": "TV",
    "pc": "PC",
    "ok": "OK",
    "id": "ID",
    "mr": "Mr",
    "mrs": "Mrs",
}

DAYS = {
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
}
MONTHS = {
    "january", "february", "march", "april", "june", "july", "august",
    "september", "october", "november", "december",
}
# "may" stays lowercase: the modal is the everyday headword; 五月 is still in the gloss.
CITIES = {
    "london", "paris", "sydney", "melbourne", "brisbane", "auckland", "wellington",
    "toronto", "vancouver", "boston", "chicago", "berlin", "rome", "madrid",
    "athens", "cairo", "delhi", "beijing", "shanghai", "tokyo", "seoul", "bangkok",
    "singapore", "dubai", "dublin", "edinburgh", "glasgow", "manchester",
    "birmingham", "oxford", "cambridge", "bristol", "cardiff",
}
COUNTRIES = {
    "australia", "canada", "britain", "england", "scotland", "wales", "ireland",
    "france", "germany", "italy", "spain", "japan", "china", "india", "egypt",
    "brazil", "mexico", "sweden", "greece", "portugal", "thailand", "korea",
}
NUMBER_WORDS = {
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
    "seventeen", "eighteen", "nineteen", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "million",
    "billion", "double", "triple", "couple", "dozen", "half", "first", "second",
    "third", "fourth", "fifth", "once", "twice", "percent", "percentage",
}
CONJ_ADVS = {
    "however", "therefore", "thus", "hence", "furthermore", "moreover",
    "nevertheless", "nonetheless", "meanwhile", "otherwise", "consequently",
    "accordingly", "instead", "besides", "likewise",
}
CONTRAST_SUB = {"although", "though", "whereas", "while", "whilst"}
CAUSAL_SUB = {"because", "since"}
DESPITE = {"despite", "notwithstanding"}
DANGER = {
    "not", "very", "also", "just", "only", "well", "so", "now", "then", "there",
    "here", "up", "out", "all", "any", "no", "too", "quite", "rather", "else",
    "even", "ever", "never", "always", "still", "already", "ago", "off", "away",
    "yes", "back", "down", "again",
}

TOPICS = [
    "urban housing", "public health", "climate policy", "higher education",
    "river pollution", "public transport", "renewable energy", "food security",
    "child development", "water management", "digital media", "migration",
    "museum funding", "soil conservation", "language learning", "city planning",
    "hospital care", "local employment", "campus housing", "reading habits",
]

NOUN_FRAMES = [
    "The lecture examined the role of {w} in {topic}.",
    "Recent studies of {topic} treat {w} as part of the argument.",
    "The passage contrasts two accounts of {w}.",
    "In the seminar, students brought examples of {w}.",
    "The class used a graph while discussing {w}.",
    "A field report describes {w} in three regions.",
    "The professor asked how {w} fits into {topic}.",
    "The reading comes back to {w} in the final paragraph.",
    "Group work asked how {w} relates to {topic}.",
    "The interviews show a pattern that involves {w}.",
    "The assignment asks for a definition of {w}.",
    "In this case, the decision depends partly on {w}.",
]
VERB_FRAMES = [
    "One aim of the project is to {w}.",
    "Students were asked to {w} and then explain their choice.",
    "The report describes groups that {w} under pressure.",
    "The lecturer returned to the question of whether to {w}.",
    "In the tutorial the class practised how to {w}.",
    "Researchers {w} for reasons the paper makes clear.",
    "The seminar showed why experts sometimes {w}.",
    "Field teams {w} before they publish a result.",
    "The conclusion explains when it is useful to {w}.",
    "The passage shows what happens when communities {w}.",
    "Before the seminar, write down why people {w}.",
    "To {w} now would change the result of the study on {topic}.",
]
ADJ_FRAMES = [
    "The second set of results was {w}.",
    "Students proposed {a} {w} response to {topic}.",
    "The lecturer described the evidence as {w}.",
    "{A} {w} approach changed the outcome of the trial.",
    "The passage presents {a} {w} view of {topic}.",
    "Participants found the task {w}, but still manageable.",
    "The second graph shows {a} {w} trend over ten years.",
    "Reviewers called the method {w} and worth repeating.",
    "The policy looks {w} when it is compared with earlier plans.",
    "Residents spoke of {a} {w} change in {topic}.",
    "The conclusion is {w}, and the writer explains why.",
    "Field notes recorded {a} {w} difference between the two sites.",
]
ADV_FRAMES = [
    "The tutor spoke {w} about {topic}.",
    "Figures should be checked {w} before you quote them.",
    "The city acted {w} after the survey on {topic}.",
    "Students wrote {w} so the argument stayed clear.",
    "The results differ {w} from the earlier report.",
    "The group met {w} to review the field notes.",
    "Conditions improved {w} in the second year.",
    "The article explains {w} how the method works.",
    "Researchers returned {w} to the same site.",
    "The policy was revised {w}, and the report says why.",
    "Costs moved {w} over the decade in the graph.",
    "Read the case {w} and note the main claim about {topic}.",
]
META_FRAMES = [
    "The tutor wrote “{w}” on the board while explaining {topic}.",
    "In an academic paragraph about {topic}, “{w}” can change the meaning.",
    "Students underlined “{w}” in a short text on {topic}.",
    "The lecturer paused after “{w}” and asked the class to paraphrase.",
    "Listening notes on {topic} should not skip the word “{w}”.",
    "A worksheet asked learners to use “{w}” in an original sentence.",
    "During the seminar, the group discussed how “{w}” works in formal English.",
    "The reading log for {topic} includes an example with “{w}”.",
    "Before the presentation, each student said “{w}” in a full sentence.",
    "In the transcript, “{w}” appears in a sentence about {topic}.",
    "The teacher contrasted two sentences that differ only by “{w}”.",
    "The style sheet reminds writers to use “{w}” with care in essays on {topic}.",
]
CONJ_FRAMES = [
    "{W}, the second experiment confirmed the result on {topic}.",
    "The sample was small. {W}, the pattern was consistent.",
    "The lecture reviewed the evidence and, {w}, turned to {topic}.",
    "Costs rose over the decade. {W}, the city revised its plan.",
    "{W}, students were asked to restate the claim in their own words.",
    "The first draft missed a source. {W}, the argument stayed clear.",
    "Attendance fell in week four. {W}, the tutor kept the same timetable.",
    "The graph levels off after 2010. {W}, the report explains why.",
]
CONTRAST_FRAMES = [
    "{W} the sample was small, the trend in {topic} was clear.",
    "{W} the first trial failed, the lab repeated it the next term.",
    "{W} earlier reports disagreed, the new figures point the same way.",
    "{W} funding was limited, the field survey on {topic} was completed.",
    "{W} the lecture moved quickly, the key term was repeated.",
    "{W} local results vary, the broader pattern is easy to see.",
    "{W} the budget was tight, the field trip still went ahead.",
    "{W} two methods were used, both pointed to the same limit.",
]
CAUSAL_FRAMES = [
    "{W} the river floods each spring, the city revised its housing plan.",
    "{W} attendance was low, the tutor recorded the lecture.",
    "{W} the data were incomplete, the team delayed publication.",
    "{W} two sources disagreed, students compared them in the essay.",
    "{W} the lab was closed, the class met in the library.",
    "The seminar ran long {w} the group kept asking about {topic}.",
    "The budget changed {w} the survey on {topic} took longer than planned.",
    "Residents moved {w} rents near the station kept rising.",
]
UNLESS_FRAMES = [
    "{W} the sample grows, the result on {topic} will stay uncertain.",
    "The trial will continue {w} the ethics board objects.",
    "{W} the units are stated, do not quote the graph.",
    "The claim stands {w} a later study contradicts it.",
    "Students may leave the line blank {w} the question applies to them.",
]
WHETHER_FRAMES = [
    "The report asks {w} the change in {topic} is temporary.",
    "Students debated {w} the method was fair.",
    "It is unclear {w} the trend will last another decade.",
    "The survey records {w} residents support the plan.",
    "The lecture ends by asking {w} the evidence is enough.",
]
DESPITE_FRAMES = [
    "{W} the small sample, the trend in {topic} was clear.",
    "The plan went ahead {w} the cost.",
    "{W} those objections, the department kept the course.",
    "Rents rose {w} the new housing plan.",
    "{W} a short delay, the field trip on {topic} still took place.",
]
CAL_FRAMES = [
    "{W} is written in full on the listening form.",
    "The field trip is scheduled for {W}.",
    "Students compared rainfall in {W} with the annual average.",
    "The seminar timetable marks {W} as a reading week.",
    "In the graph, {W} is the month when the line peaks.",
    "The lecture series begins in {W} and runs for six weeks.",
    "Write {W} rather than a number on this answer line.",
    "The archive closes for a day in {W}.",
]
DAY_FRAMES = [
    "The tutorial meets on {W} morning.",
    "{W} is written in full on the attendance sheet.",
    "Students compared the {W} lecture with the one later in the week.",
    "The library stays open late on {W}.",
    "In the timetable, {W} is marked as a field day.",
    "The recording asks you to spell {W}.",
    "Office hours are on {W}, not at the weekend.",
    "The graph treats {W} as the start of the working week.",
]
PLACE_FRAMES = [
    "The accommodation form lists {W} as the city.",
    "Students compared weekly rent in {W} with rent near their own campus.",
    "A guest asked for the spelling of a street name in {W}.",
    "The talk's map puts a star on {W}.",
    "Field interviews for the housing study were recorded in {W}.",
    "The reading passage contrasts transport in {W} with another city.",
    "Write {W} in full if the form asks for a place name.",
    "The seminar used {W} as a case of rapid urban growth.",
]
COUNTRY_FRAMES = [
    "The form asks whether the student is from {W}.",
    "Students compared living costs in {W} with costs at home.",
    "Write {W} in full when the form asks for a country.",
    "The seminar used a housing survey from {W}.",
    "A guest spelled {W} letter by letter.",
    "The graph compares energy use in {W} with two other countries.",
    "In the lecture, {W} is the case study for {topic}.",
    "Listening practice included the spelling of {W}.",
]
NUM_FRAMES = [
    "On the form, this answer is written as {w}.",
    "The lecturer said {w} and then paused for the class to write it.",
    "In the listening notes, {w} is spelled out instead of using digits.",
    "The chart key uses the word {w}.",
    "Students repeated {w} so the recording stayed clear.",
    "The table header is the word {w}, not a numeral.",
    "A worksheet asked the group to spell {w}.",
    "The transcript prints {w} where the speaker gave a number.",
]

VIS_RULES: list[tuple[str, list[str]]] = [
    ("health", ["疾病", "医疗", "医药", "健康", "治疗", "症状", "医院", "临床", "卫生", "疫苗", "营养", "饮食", "心理"]),
    ("school", ["学校", "学生", "课程", "学习", "教育", "考试", "大学", "老师", "教师", "研究", "学术", "图书馆", "作业", "讲座"]),
    ("science", ["科学", "实验", "理论", "化学", "物理", "生物", "技术", "数据", "假设", "分子", "原子", "基因"]),
    ("speech", ["说话", "讲话", "语言", "词语", "词汇", "对话", "讨论", "交流", "写作", "阅读", "听力", "发音"]),
    ("time", ["时间", "时刻", "时期", "日期", "星期", "月份", "时钟", "小时", "分钟", "季节", "早晨", "下午", "晚上", "年代", "世纪"]),
    ("number", ["数字", "数目", "数量", "百分", "比例", "计算", "数学", "统计"]),
    ("water", ["水流", "海洋", "河流", "湖泊", "雨水", "洪水", "波浪", "港口", "岛屿", "海岸", "渔业"]),
    ("animal", ["动物", "鸟类", "鱼类", "昆虫", "野兽"]),
    ("plant", ["植物", "树木", "花朵", "森林", "叶子", "农业", "作物", "种子", "土壤"]),
    ("food", ["食物", "食品", "用餐", "饮料", "烹饪", "餐厅"]),
    ("body", ["身体", "头部", "双手", "眼睛", "耳朵", "血液", "骨骼", "皮肤", "肌肉", "大脑"]),
    ("feeling", ["感情", "情绪", "喜爱", "愤怒", "恐惧", "悲伤", "焦虑", "心情", "态度", "动机"]),
    ("nature", ["自然", "环境", "气候", "生态", "土地", "山脉", "天气", "能源", "污染", "动物栖息"]),
    ("travel", ["旅行", "交通", "运输", "飞机", "火车", "汽车", "轮船", "车票"]),
    ("home", ["房屋", "家庭", "房间", "住所", "公寓", "租金", "家具", "厨房"]),
    ("place", ["地方", "地点", "城市", "国家", "地区", "地图", "位置", "方向", "街道", "建筑"]),
    ("money", ["金钱", "货币", "价格", "成本", "税收", "金融", "投资", "预算", "费用", "经济", "工资"]),
    ("law", ["法律", "权利", "犯罪", "政策", "规则", "合同", "法院", "政府", "法规"]),
    ("society", ["社会", "文化", "人口", "社区", "政治", "媒体", "历史", "传统"]),
    ("person", ["人们", "个人", "孩子", "妇女", "男人", "朋友", "父母"]),
    ("work", ["工作", "职业", "公司", "商业", "工业", "就业", "管理", "员工"]),
    ("motion", ["移动", "运动", "奔跑", "变化", "增长", "下降", "流动", "速度", "上升"]),
    ("art", ["艺术", "音乐", "绘画", "文学", "设计", "建筑风格"]),
    ("object", ["物体", "工具", "机器", "材料", "设备", "物品", "装置", "仪器"]),
]

SCENES = {
    "health": ["诊室里一盏暖灯照着桌上一张简单的体征表", "校园诊所的玻璃瓶和一支温度计并排放着", "白瓷盘上只有一粒药片和一张日期标签"],
    "school": ["阶梯教室的黑板只留下一个关键词", "图书馆长桌上摊开一本章节被夹住的书", "研讨室里三把椅子围着一份提纲"],
    "science": ["实验台上一个烧杯对着窗户的光", "坐标纸上一条干净的曲线", "显微镜旁边一张只写了样本编号的卡片"],
    "speech": ["讲座话筒前一张写着关键词的卡片", "两个人在走廊里对着笔记本交谈", "黑板上一个被圈出的词"],
    "time": ["墙上的圆钟停在整点，旁边是一页日历", "沙漏里的沙刚好走过一半", "课表上被荧光笔划过的一格"],
    "number": ["方格纸上一个被圈起的数字", "天平两边一样高", "柱状图里最矮的那一根被点了名"],
    "water": ["窗边一条被光照亮的河，水面一圈涟漪", "实验桌上的玻璃瓶盛着清水", "雨后石板路的水洼映出楼影"],
    "animal": ["田野边缘一只停住的鸟", "浅水里一尾安静的鱼", "标本室里一个简单的轮廓"],
    "plant": ["窗台上一盆叶子正对着光", "田垄里一行幼苗", "被压平的叶片夹在笔记本里"],
    "food": ["食堂托盘里一份简单的饭", "实验厨房的台面上一个贴了标签的罐子", "菜单上被划掉又写下的一行"],
    "body": ["解剖示意图上只有一个被点亮的部位", "运动实验室里一只举起的手", "体检表上一个被圈出的项目"],
    "feeling": ["一张只画了眉眼的简笔脸", "窗边一个人看着雨发呆", "两张椅子之间留着一段沉默"],
    "nature": ["远山、一条河和一小片树林的剪影", "风吹过草地，云很低", "岩石断面上清晰的一层层纹理"],
    "travel": ["站台尽头一列刚停稳的车", "一张折过角的路线图", "行李架上一个贴着标签的箱子"],
    "home": ["暖色的房间，窗和一张桌子", "钥匙放在门口的小碟里", "出租广告上的一张户型草图"],
    "place": ["一张简化地图，红点标着目的地", "街角的路牌指向两条路", "城市天际线被收成一条细线"],
    "money": ["桌上一枚硬币压着收据", "账本里被画线的一行", "天平一边是硬币，一边是一张纸"],
    "law": ["一枚小印章盖在文件角上", "台阶通向一扇对称的门", "条款旁边一条红线"],
    "society": ["广场上几个小小的人影", "报纸头版被折成一栏", "社区公告栏上重叠的通知"],
    "person": ["一个侧影站在窗前", "两只握在一起的手", "证件照大小的一张简笔人脸"],
    "work": ["办公桌上的台灯和一叠文件", "工牌挂在椅背上", "会议室白板只留下一个议程"],
    "motion": ["箭头穿过一条上升的折线", "脚步停在路口的白线前", "风把窗帘吹起一个角"],
    "art": ["画架上一个未完成的色块", "乐谱上被圈出的一小节", "展墙上一个安静的方框"],
    "object": ["桌面中央一件被光圈住的物品", "工具箱里只露出一个把手", "标签贴在一个朴素的盒子上"],
    "abstract": ["暖色卡片中央一枚朱印", "打开的笔记本上只有一个简单符号", "台灯下的索引卡，旁边一个箭头"],
}

POS_LABEL = {
    "n": "名词", "v": "动词", "j": "形容词", "d": "副词", "p": "介词",
    "c": "连词", "r": "代词", "a": "冠词", "m": "数词", "i": "感叹词", "u": "词",
}
CONS = set("bcdfghjklmnpqrstvwxyzθðʃʒŋɹɫʔβɸɣχʁɦħʕ")


def find_file(name: str, url: str | None) -> Path:
    for folder in (EXTRA, CACHE):
        candidate = folder / name
        if candidate.exists() and candidate.stat().st_size > 0:
            return candidate
    if not url:
        raise SystemExit(f"missing {name}")
    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / name
    print(f"downloading {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "cijie-lexicon-build"})
    with urllib.request.urlopen(req, timeout=120) as response, dest.open("wb") as handle:
        handle.write(response.read())
    return dest


def lemma_of(exchange: str, word: str) -> str:
    for part in (exchange or "").split("/"):
        if part.startswith("0:") and len(part) > 2:
            return part[2:].lower()
    return word.lower()


def ok_hyphen(word: str) -> bool:
    if "-" not in word:
        return True
    return all(len(part) >= 2 for part in word.split("-"))


def name_only(translation: str) -> bool:
    lines = [line.strip() for line in translation.splitlines() if line.strip()]
    if not lines:
        return True
    useful = [line for line in lines if "人名" not in line and "姓氏" not in line]
    return not useful


def load_awl() -> set[str]:
    path = ROOT / "data-src" / "awl_headwords.txt"
    words = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip().lower()
        if WORD_RE.match(line):
            words.add(line)
    if len(words) < 560:
        raise SystemExit(f"AWL list looks short: {len(words)}")
    return words


def load_ipa(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if "\t" not in line:
                continue
            word, ipa = line.split("\t", 1)
            key = word.strip().lower()
            if key and key not in out:
                out[key] = ipa.strip()
    return out


def first_ipa(raw: str | None) -> str | None:
    if not raw:
        return None
    part = re.split(r"\s*,\s*", raw.strip())[0].strip().strip("/")
    part = part.strip()
    return part or None


def ecdict_phone(raw: str | None) -> str | None:
    if not raw:
        return None
    text = raw.strip().replace("ә", "ə").replace("'", "ˈ").replace(" ", "")
    return text or None


def norm_pos(raw: str) -> str:
    raw = raw.lower()
    table = {
        "n": "n", "pl": "n", "noun": "n",
        "v": "v", "vt": "v", "vi": "v", "verb": "v", "aux": "v", "modal": "v",
        "a": "j", "adj": "j",
        "ad": "d", "adv": "d",
        "prep": "p", "conj": "c", "pron": "r", "art": "a", "det": "a",
        "num": "m", "int": "i", "interj": "i",
    }
    return table.get(raw, "u")


def parse_senses(translation: str) -> list[tuple[str, str]]:
    text = translation.replace("\r\n", "\n").replace("\r", "\n").replace("\\n", "\n")
    senses: list[tuple[str, str]] = []
    for line in text.split("\n"):
        line = line.strip()
        if not line or "[计]" in line or "[网络]" in line or "DOS" in line:
            continue
        match = POS_RE.match(line)
        if match:
            senses.append((norm_pos(match.group(1)), tidy(match.group(2))))
        else:
            senses.append(("u", tidy(line)))
    if senses:
        return senses
    fallback = tidy(re.sub(r"\[[^\]]+\]", "", text.replace("\n", " ")))
    return [("u", fallback or "（词典未给出简明释义）")]


def tidy(text: str) -> str:
    text = re.sub(r"\[[^\]]+\]", "", text)
    text = text.replace(";", "；").replace(",", "，")
    text = re.sub(r"\s*([，；])\s*", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip(" ，；")
    return text


def short_gloss(senses: list[tuple[str, str]]) -> str:
    body = senses[0][1] if senses else ""
    parts = [part.strip() for part in re.split(r"[，；]", body) if part.strip()]
    text = "；".join(parts[:3]) if parts else body
    if len(text) > 28:
        text = text[:28].rstrip("；， ") + "…"
    return text or "释义见卡片"


def full_gloss(senses: list[tuple[str, str]]) -> str:
    chunks = []
    for pos, body in senses[:4]:
        if not body:
            continue
        label = POS_LABEL.get(pos, "")
        piece = f"{label} {body}" if label and pos != "u" else body
        chunks.append(piece[:90])
    text = " / ".join(chunks)
    return text[:240] if text else "释义见卡片"


def primary_pos(senses: list[tuple[str, str]]) -> str:
    for pos, _body in senses:
        if pos != "u":
            return pos
    return "u"


def forms_of(exchange: str) -> tuple[str, list[str]]:
    labels = {
        "p": "过去式", "d": "过去分词", "i": "现在分词", "3": "第三人称",
        "r": "比较级", "t": "最高级", "s": "复数",
    }
    parts = []
    alts = []
    for item in (exchange or "").split("/"):
        if ":" not in item:
            continue
        key, value = item.split(":", 1)
        if key in labels and value:
            parts.append(f"{labels[key]} {value}")
            alts.append(value)
        if len(parts) >= 4:
            break
    return "，".join(parts), alts


def needs_an(word: str, ipa: str | None) -> bool:
    if ipa:
        stripped = re.sub(r"[ˈˌ./\s]", "", ipa)
        if stripped:
            char = stripped[0]
            if char.lower() in CONS or char in CONS:
                return False
            return True
    return word[:1].lower() in "aeiou"


def pick_frames(word: str, frames: list[str]) -> list[str]:
    count = len(frames)
    if count == 0:
        return []
    digest = int(hashlib.sha256(word.encode()).hexdigest(), 16)
    start = digest % count
    return [frames[(start + offset) % count] for offset in range(min(5, count))]


def fill_frames(word: str, display: str, frames: list[str], ipa: str | None) -> list[str]:
    digest = int(hashlib.sha256(word.encode()).hexdigest(), 16)
    article = "an" if needs_an(display, ipa) else "a"
    capital_article = article[:1].upper() + article[1:]
    shown = display[:1].upper() + display[1:] if display.lower() != "i" else "I"
    if display == "I":
        shown = "I"
    sentences = []
    for index, frame in enumerate(pick_frames(word, frames)):
        topic = TOPICS[(digest + index * 3) % len(TOPICS)]
        sentences.append(frame.format(w=display, W=shown, topic=topic, a=article, A=capital_article))
    return sentences


def build_sentences(word: str, display: str, pos: str, ipa: str | None, hand: dict[str, list[str]]) -> list[str]:
    if word in hand:
        return list(hand[word])
    if word in CONJ_ADVS:
        return fill_frames(word, display, CONJ_FRAMES, ipa)
    if word in CONTRAST_SUB:
        return fill_frames(word, display, CONTRAST_FRAMES, ipa)
    if word in CAUSAL_SUB:
        return fill_frames(word, display, CAUSAL_FRAMES, ipa)
    if word == "unless":
        return fill_frames(word, display, UNLESS_FRAMES, ipa)
    if word == "whether":
        return fill_frames(word, display, WHETHER_FRAMES, ipa)
    if word in DESPITE:
        return fill_frames(word, display, DESPITE_FRAMES, ipa)
    if word in DAYS:
        return fill_frames(word, display, DAY_FRAMES, ipa)
    if word in MONTHS:
        return fill_frames(word, display, CAL_FRAMES, ipa)
    if word in CITIES:
        return fill_frames(word, display, PLACE_FRAMES, ipa)
    if word in COUNTRIES:
        return fill_frames(word, display, COUNTRY_FRAMES, ipa)
    if word in NUMBER_WORDS or pos == "m":
        return fill_frames(word, display, NUM_FRAMES, ipa)
    if pos in {"p", "c", "r", "a", "i"} or word in DANGER:
        return fill_frames(word, display, META_FRAMES, ipa)
    if pos == "v":
        return fill_frames(word, display, VERB_FRAMES, ipa)
    if pos == "j":
        return fill_frames(word, display, ADJ_FRAMES, ipa)
    if pos == "d":
        return fill_frames(word, display, ADV_FRAMES, ipa)
    if pos == "n":
        return fill_frames(word, display, NOUN_FRAMES, ipa)
    return fill_frames(word, display, META_FRAMES, ipa)


def contains_word(sentence: str, word: str, display: str, alts: list[str]) -> bool:
    tokens = {token.lower() for token in TOKEN_RE.findall(sentence)}
    targets = {word.lower(), display.lower(), *(alt.lower() for alt in alts)}
    return bool(tokens & targets)


def choose_vis(gloss: str) -> str:
    for vis, keys in VIS_RULES:
        for key in keys:
            if key in gloss:
                return vis
    return "abstract"


def mnemonic(display: str, gloss: str, vis: str) -> str:
    scenes = SCENES[vis]
    digest = int(hashlib.sha256(display.encode()).hexdigest(), 16)
    scene = scenes[digest % len(scenes)]
    short = gloss if len(gloss) <= 18 else gloss[:18].rstrip("；， ") + "…"
    return (
        f"象形核心记忆：想象{scene}。把这幅画和核心意思「{short}」绑在一起，"
        f"词形是 {display}。这是帮助记忆的画面，不是词源，也不是字典释义。"
    )


def freq_label(rank: int) -> str:
    if rank <= 1000:
        return "极高频"
    if rank <= 3000:
        return "高频"
    if rank <= 8000:
        return "中频"
    if rank <= 20000:
        return "中低频"
    return "拓展"


def display_of(word: str) -> str:
    if word in DISPLAY:
        return DISPLAY[word]
    if word in DAYS or word in MONTHS or word in CITIES or word in COUNTRIES:
        return word[:1].upper() + word[1:]
    return word


def wordnet_home() -> Path:
    candidates = [
        EXTRA / "nltk_data" / "corpora" / "wordnet",
        CACHE / "nltk_data" / "corpora" / "wordnet",
        CACHE / "wordnet",
    ]
    for folder in candidates:
        if (folder / "data.noun").exists():
            return folder
    import io
    import zipfile

    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / "nltk_data" / "corpora"
    dest.mkdir(parents=True, exist_ok=True)
    url = "https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/wordnet.zip"
    print("downloading WordNet", flush=True)
    req = urllib.request.Request(url, headers={"User-Agent": "cijie-lexicon-build"})
    with urllib.request.urlopen(req, timeout=120) as response:
        payload = response.read()
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        archive.extractall(dest)
    folder = dest / "wordnet"
    if not (folder / "data.noun").exists():
        raise SystemExit("WordNet zip did not contain data.noun")
    return folder


def _iter_synsets(path: Path):
    with path.open(encoding="utf-8", errors="ignore") as handle:
        for line in handle:
            if not line or line[0] == " ":
                continue
            bar = line.find("|")
            head = line[:bar] if bar >= 0 else line
            parts = head.split()
            if len(parts) < 4:
                continue
            offset, ss_type = parts[0], parts[2]
            try:
                word_count = int(parts[3], 16)
            except ValueError:
                continue
            words: list[str] = []
            index = 4
            for _ in range(word_count):
                if index >= len(parts):
                    break
                words.append(parts[index])
                index += 2
            pointers: list[tuple[str, str, str, str]] = []
            if index < len(parts):
                try:
                    pointer_count = int(parts[index])
                except ValueError:
                    pointer_count = 0
                index += 1
                for _ in range(pointer_count):
                    if index + 3 >= len(parts):
                        break
                    pointers.append((parts[index], parts[index + 1], parts[index + 2], parts[index + 3]))
                    index += 4
            yield offset, ss_type, words, pointers


def _sense_offsets(path: Path) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    with path.open(encoding="utf-8", errors="ignore") as handle:
        for line in handle:
            parts = line.split()
            if not parts:
                continue
            offsets = [part for part in parts if len(part) == 8 and part.isdigit()]
            if offsets:
                found.setdefault(parts[0].lower(), offsets[:3])
    return found


def fill_related(records: list[dict], folder: Path) -> None:
    """Most frequent WordNet sense only. Stdlib parser, no NLTK at runtime."""
    file_for = {"n": "noun", "v": "verb", "j": "adj", "d": "adv"}
    ss_keys = {"n": ("n",), "v": ("v",), "a": ("j", "a"), "s": ("j", "a"), "r": ("d", "r")}
    synsets: dict[tuple[str, str], tuple[list[str], list[tuple[str, str, str, str]]]] = {}
    first: dict[str, dict[str, str]] = {}
    for pos, kind in file_for.items():
        for offset, ss_type, words, pointers in _iter_synsets(folder / f"data.{kind}"):
            for key in ss_keys.get(ss_type, (pos,)):
                synsets[(key, offset)] = (words, pointers)
        first[pos] = _sense_offsets(folder / f"index.{kind}")

    def consider(name: str, bucket: list[str], seen: set[str]) -> None:
        text = name.replace("_", " ")
        low = text.lower()
        if " " in text or low in seen or len(bucket) >= 6:
            return
        if not re.fullmatch(r"[A-Za-z][A-Za-z'-]*", text):
            return
        seen.add(low)
        bucket.append(text)

    for record in records:
        pos = record["pos"]
        if pos not in file_for:
            continue
        offsets = (first[pos].get(record["w"]) or [])[:1]
        chosen_syn: list[str] = []
        chosen_ant: list[str] = []
        for offset in offsets:
            packed = synsets.get((pos, offset))
            if not packed:
                continue
            words, pointers = packed
            syn: list[str] = []
            ant: list[str] = []
            seen_s = {record["w"]}
            seen_a = {record["w"]}
            for name in words:
                if name.lower() != record["w"]:
                    consider(name, syn, seen_s)
            try:
                source_index = [name.lower() for name in words].index(record["w"]) + 1
            except ValueError:
                source_index = 0
            for symbol, target, target_pos, code_text in pointers:
                if symbol != "!":
                    continue
                try:
                    code = int(code_text, 16)
                except ValueError:
                    continue
                pointer_source = (code >> 8) & 0xFF
                pointer_target = code & 0xFF
                if pointer_source not in (0, source_index):
                    continue
                target_pack = synsets.get((target_pos, target))
                if not target_pack:
                    continue
                target_words = target_pack[0]
                picked = target_words if pointer_target == 0 else target_words[pointer_target - 1:pointer_target]
                for name in picked:
                    consider(name, ant, seen_a)
            if syn or ant:
                chosen_syn, chosen_ant = syn, ant
                break
        record["syn"] = chosen_syn
        record["ant"] = chosen_ant


def better(old: dict, new: dict) -> bool:
    """True if new should replace old."""
    old_rank = old["bnc"] or 10**9
    new_rank = new["bnc"] or 10**9
    old_core = bool(old["tags"] & {"gk", "zk"})
    new_core = bool(new["tags"] & {"gk", "zk"})
    if old_core != new_core:
        return new_core and not old_core
    if new_rank != old_rank:
        return new_rank < old_rank
    return len(new["translation"]) > len(old["translation"])


def load_rows(path: Path, listening: dict[str, dict], awl: set[str]) -> dict[str, dict]:
    kept: dict[str, dict] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            word = row["word"]
            if not WORD_RE.match(word) or not ok_hyphen(word):
                continue
            key = word.lower()
            if len(key) == 1 and key not in {"a", "i"}:
                continue
            translation = row["translation"] or ""
            if not CJK_RE.search(translation) or name_only(translation):
                continue
            inflected = lemma_of(row["exchange"] or "", word) != key
            if inflected and key not in awl and key not in listening and key not in FORCE:
                continue
            tags = set((row["tag"] or "").split())
            bnc = int(row["bnc"] or 0)
            wanted = bool(tags & EXAM) or key in awl or key in listening or key in FORCE
            if not wanted:
                continue
            item = {
                "tags": tags,
                "bnc": bnc,
                "frq": int(row["frq"] or 0),
                "translation": translation,
                "phonetic": row["phonetic"] or "",
                "exchange": row["exchange"] or "",
            }
            if key not in kept or better(kept[key], item):
                kept[key] = item
    return kept


def assign(key: str, tags: set[str], awl: set[str], listening: dict[str, dict]) -> dict:
    core = bool(tags & {"gk", "zk"}) or key in FORCE
    is_awl = key in awl
    is_cet4 = "cet4" in tags
    band = ("ielts" in tags) and not core and not is_awl
    if core:
        primary = 1
    elif is_awl:
        primary = 2
    elif band:
        primary = 3
    elif is_cet4:
        primary = 4
    else:
        primary = 5
    level = int(listening.get(key, {}).get("lv") or 0)
    if primary == 5 and level and not (tags & EXAM) and not is_awl:
        primary = level
    return {
        "p": primary,
        "core": int(core),
        "awl": int(is_awl),
        "band": int(band),
        "cet4": int(is_cet4),
        "lv": level,
    }


def in_stage(rec: dict, stage: int) -> bool:
    if rec["p"] == stage or rec["lv"] == stage:
        return True
    if stage == 1 and rec["core"]:
        return True
    if stage == 2 and rec["awl"]:
        return True
    if stage == 3 and rec["band"]:
        return True
    if stage == 4 and rec["cet4"]:
        return True
    return False


def validate(words: list[dict], awl: set[str]) -> None:
    errors = []
    if len(words) < 10000:
        errors.append(f"unique {len(words)} < 10000")
    seen = set()
    for word in words:
        key = word["w"]
        if key in seen:
            errors.append(f"duplicate {key}")
        seen.add(key)
        if not word["zh"] or not word["z"] or not word["mm"] or not word["vis"]:
            errors.append(f"missing field {key}")
        if word["root"] is not None:
            errors.append(f"unexpected root {key}")
        if len(word["ex"]) != 5 or len(set(word["ex"])) < 5:
            errors.append(f"sentences {key}")
        for sentence in word["ex"]:
            if len(sentence) < 20:
                errors.append(f"short sentence {key}: {sentence}")
            folded = sentence.casefold()
            if any(ban in folded or ban in sentence for ban in BANNED):
                errors.append(f"banned text {key}")
            if not contains_word(sentence, key, word.get("d") or key, []):
                errors.append(f"sentence misses {key}: {sentence}")
        if not 1 <= word["p"] <= 5:
            errors.append(f"stage {key}")
    missing_awl = sorted(awl - seen)
    if len(missing_awl) > 15:
        errors.append(f"missing AWL {missing_awl[:12]}")
    stage1 = sum(1 for word in words if word["core"])
    if stage1 < 3000:
        errors.append(f"stage1 core only {stage1}")
    if errors:
        print("VALIDATION FAILED")
        for line in errors[:40]:
            print(" -", line)
        raise SystemExit(1)
    print("validation ok", len(words), "unique;", "stage1 core", stage1)


def main() -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    from handmade_sentences import HAND
    from listening_lexicon import merged

    listening = merged()
    awl = load_awl()
    ecdict = find_file(
        "ecdict.csv",
        "https://raw.githubusercontent.com/skywind3000/ECDICT/master/ecdict.csv",
    )
    uk_ipa = load_ipa(find_file(
        "en_UK.txt",
        "https://raw.githubusercontent.com/open-dict-data/ipa-dict/master/data/en_UK.txt",
    ))
    us_ipa = load_ipa(find_file(
        "en_US.txt",
        "https://raw.githubusercontent.com/open-dict-data/ipa-dict/master/data/en_US.txt",
    ))
    print("loading ECDICT…")
    rows = load_rows(ecdict, listening, awl)
    print("rows", len(rows), flush=True)

    built = []
    missing_listen = sorted(set(listening) - set(rows))
    for key, row in rows.items():
        senses = parse_senses(row["translation"])
        pos = primary_pos(senses)
        flags = assign(key, row["tags"], awl, listening)
        display = display_of(key)
        uk = first_ipa(uk_ipa.get(key))
        us = first_ipa(us_ipa.get(key))
        extra = None
        ik = None
        if uk or us:
            ik = "ipa-dict"
        else:
            extra = ecdict_phone(row["phonetic"])
            if extra:
                ik = "ecdict"
        ipa_for_article = uk or us or extra
        gloss = short_gloss(senses)
        zh = full_gloss(senses)
        form_text, _alts = forms_of(row["exchange"])
        rank = RANK_OVERRIDE.get(key, row["bnc"] if row["bnc"] else (100000 + row["frq"] if row["frq"] else 10**9))
        vis = choose_vis(zh + gloss)
        tip = listening.get(key, {}).get("tip", "")
        record = {
            "w": key,
            "pos": pos,
            "pl": POS_LABEL.get(pos, "词"),
            "zh": zh,
            "z": gloss,
            "p": flags["p"],
            "core": flags["core"],
            "awl": flags["awl"],
            "band": flags["band"],
            "cet4": flags["cet4"],
            "lv": flags["lv"],
            "tip": tip,
            "fq": freq_label(rank if rank < 100000 else 10**9),
            "ex": build_sentences(key, display, pos, ipa_for_article, HAND),
            "forms": form_text,
            "root": None,
            "syn": [],
            "ant": [],
            "mm": mnemonic(display, gloss, vis),
            "vis": vis,
            "_rank": rank,
        }
        if display != key:
            record["d"] = display
        if uk:
            record["uk"] = uk
        if us:
            record["us"] = us
        if extra:
            record["ph"] = extra
        if ik:
            record["ik"] = ik
        built.append(record)

    print(f"words {len(built)}; reading WordNet…", flush=True)
    fill_related(built, wordnet_home())
    print("WordNet done", flush=True)
    built.sort(key=lambda item: (item["_rank"], item["w"]))
    validate(built, awl)

    if OUT.exists():
        for old in OUT.glob("chunks/*.json"):
            old.unlink()
    (OUT / "chunks").mkdir(parents=True, exist_ok=True)

    index = []
    for chunk_id in range(0, len(built), CHUNK):
        chunk_words = built[chunk_id:chunk_id + CHUNK]
        number = chunk_id // CHUNK
        payload = []
        for word in chunk_words:
            flags = (word["core"] << 0) | (word["awl"] << 1) | (word["band"] << 2) | (word["cet4"] << 3)
            entry = {
                "w": word["w"],
                "z": word["z"],
                "p": word["p"],
                "c": number,
                "f": word["_rank"],
                "g": flags,
                "pos": word["pos"],
            }
            if word["lv"]:
                entry["lv"] = word["lv"]
            if "d" in word:
                entry["d"] = word["d"]
            index.append(entry)
            clean = {k: v for k, v in word.items() if k != "_rank"}
            payload.append(clean)
        (OUT / "chunks" / f"{number:03d}.json").write_text(
            json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )

    stage_counts = {}
    for stage in range(1, 6):
        stage_counts[str(stage)] = {
            "queue": sum(1 for word in built if in_stage(word, stage)),
            "primary": sum(1 for word in built if word["p"] == stage),
            "listen": sum(1 for word in built if word["lv"] == stage),
        }
    ipa_dict_n = sum(1 for word in built if word.get("ik") == "ipa-dict")
    ecdict_ipa_n = sum(1 for word in built if word.get("ik") == "ecdict")
    syn_n = sum(1 for word in built if word["syn"])
    ant_n = sum(1 for word in built if word["ant"])
    manifest = {
        "name": "词阶",
        "unique": len(built),
        "chunks": (len(built) + CHUNK - 1) // CHUNK,
        "built": "2026-11-27",
        "stageCounts": stage_counts,
        "ipaDict": ipa_dict_n,
        "ecdictPhonetic": ecdict_ipa_n,
        "withSynonyms": syn_n,
        "withAntonyms": ant_n,
        "listeningTagged": sum(1 for word in built if word["lv"]),
        "listeningMissing": missing_listen[:40],
        "listeningMissingCount": len(missing_listen),
        "awl": len(awl),
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    notices = """词阶数据说明
============

中文释义、词频、考试标签、词形变化来自 ECDICT（MIT License）。
Copyright (c) Linwei / skywind3000. https://github.com/skywind3000/ECDICT

英式 / 美式国际音标来自 ipa-dict（MIT License），能对上的词才显示为国际音标。
Copyright (c) 2016 dohliam. https://github.com/open-dict-data/ipa-dict
对不上 ipa-dict 时，若 ECDICT 有音标，则标明「词典音标」，不把它叫作严格国际音标。

同义词和反义词来自 Princeton WordNet 3.0。
WordNet 3.0 Copyright 2006 by Princeton University.
WordNet 的许可要求保留其版权声明与免责声明。本站不使用 Princeton 之名做宣传。
许可全文见 https://wordnet.princeton.edu/license-and-commercial-use

学术词表（AWL）词头采用 Averil Coxhead 公布的 570 个 word family headwords。
Coxhead, A. (2000). A new academic word list. TESOL Quarterly, 34(2), 213–238.
https://www.wgtn.ac.nz/lals/resources/academicwordlist

阶段一高中核心来自 ECDICT 的 gk（高考）与 zk（中考）标签，不是任何教辅的扫描词表。
阶段三用 ECDICT 的 ielts 标签中、尚未进入前两阶段的词，作为商业「538」词表的公开替代，并非那本词书的原文。
阶段四用 ECDICT 的 cet4 标签，作为四级水平的公开替代，不收录任何四级教材或真题原文。
阶段五收录尚未进入前四阶段的 cet6 / ky / toefl / gre 等公开标签词。
不收录王陆语料库，不收录剑桥雅思真题句子。

例句、象形记忆和听力提示均为本项目原创，只供理解词义。
词根词缀没有可靠的开放词源条目时写「暂无」，不编造词源。
"""
    (OUT / "NOTICES.txt").write_text(notices, encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    print("missing listening sample", missing_listen[:25])
    for sample in ("the", "an", "abandon", "hypothesis", "library", "schedule", "people", "time", "beautiful", "london", "monday"):
        found = next((word for word in built if word["w"] == sample), None)
        if not found:
            print("MISSING SAMPLE", sample)
            continue
        print("---", found.get("d") or found["w"], found["pl"], found["z"], "p", found["p"], "lv", found["lv"])
        print(" ipa", found.get("uk"), found.get("us"), found.get("ph"), found.get("ik"))
        print(" syn", found["syn"], "ant", found["ant"])
        for sentence in found["ex"]:
            print("  ", sentence)


if __name__ == "__main__":
    main()

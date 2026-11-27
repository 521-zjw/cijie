"""Listening-answer vocabulary compiled from public task types.

Sections of the IELTS listening paper are publicly described (forms, maps,
campus conversations, lectures). This list is an original study list of
words that commonly fill those answer slots. It is not taken from any
past paper, answer key, or the Wang Lu corpus.
"""

# word, level 1-5, category, extra spelling/study tip (may be empty)
ENTRIES: list[tuple[str, int, str, str]] = []

def add(level: int, category: str, words: list[str], tip: str = "") -> None:
    for word in words:
        ENTRIES.append((word.strip().lower(), level, category, tip))

add(1, "personal", [
    "name", "surname", "address", "postcode", "nationality", "occupation",
    "student", "passport", "birthday", "married", "single", "male", "female",
    "telephone", "mobile", "email", "signature", "age", "job", "adult",
    "child", "parent", "husband", "wife", "friend", "colleague", "title",
    "mr", "mrs", "miss", "doctor",
])
add(1, "spell", ["accommodation"], "两个 c，两个 m。")
add(1, "spell", ["address"], "两个 d，两个 s。")
add(1, "spell", ["tomorrow"], "一个 m，两个 r。")
add(1, "spell", ["wednesday"], "拼写里保留 d，不要按读音删字母。")
add(1, "spell", ["february"], "拼写里有第一个 r，即使口语里常常弱读。")
add(1, "spell", ["library"], "注意中间的 r，不要写成 libary。")
add(1, "spell", ["restaurant"], "中间是 au，结尾是 ant。")
add(1, "spell", ["queue"], "五个字母：q-u-e-u-e。")
add(1, "spell", ["receipt"], "p 不发音，但拼写要保留。")
add(1, "spell", ["island"], "s 不发音。")
add(1, "spell", ["honest"], "h 不发音。")
add(1, "spell", ["answer"], "w 不发音。")
add(1, "spell", ["write"], "w 不发音。")
add(1, "spell", ["autumn"], "n 不发音。")
add(1, "spell", ["column"], "n 不发音。")
add(1, "spell", ["design"], "g 不发音。")
add(1, "spell", ["knowledge"], "开头的 k 不发音。")
add(1, "spell", ["debt"], "b 不发音。")
add(1, "spell", ["doubt"], "b 不发音。")
add(1, "spell", ["foreign"], "注意 eign 的拼写。")
add(1, "spell", ["psychology"], "开头的 p 不发音。")
add(1, "spell", ["character"], "这里的 ch 读作 k。")
add(1, "spell", ["committee"], "两个 m，两个 t。")
add(1, "spell", ["necessary"], "一个 c，两个 s。")
add(1, "spell", ["recommend"], "一个 c，两个 m。")
add(1, "spell", ["opportunity"], "两个 p。")
add(1, "spell", ["professional"], "一个 f，两个 s。")
add(1, "spell", ["successful"], "两个 c，两个 s。")
add(1, "spell", ["definitely"], "中间是 finite，不是 finate。")
add(1, "spell", ["separate"], "作形容词时中间是 a。")
add(1, "spell", ["environment", "government"], "n 在 m 前面，不要漏掉 n。")
add(1, "spell", ["occurrence"], "两个 c，两个 r。")
add(1, "spell", ["embarrass"], "两个 r，两个 s。")
add(1, "spell", ["schedule"], "英式常以 sh 开头，美式常以 sk 开头。")

add(1, "date", [
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
    "january", "february", "march", "april", "may", "june", "july", "august",
    "september", "october", "november", "december", "morning", "afternoon",
    "evening", "night", "weekend", "today", "tomorrow", "yesterday", "fortnight",
    "midnight", "noon", "quarter", "calendar", "date", "month", "year", "week",
    "daily", "weekly", "monthly", "annual", "century", "decade",
])
add(1, "number", [
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
    "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "thirty", "forty",
    "fifty", "sixty", "seventy", "eighty", "ninety", "hundred", "thousand",
    "million", "billion", "double", "triple", "couple", "dozen", "half",
    "first", "second", "third", "fourth", "fifth", "once", "twice", "percent",
    "percentage",
])
add(1, "home", [
    "flat", "apartment", "hostel", "hotel", "rent", "deposit", "bill",
    "landlord", "tenant", "bedroom", "kitchen", "bathroom", "furniture",
    "heating", "electricity", "gas", "water", "internet", "available",
    "vacant", "share", "ensuite", "garage", "garden", "balcony", "ceiling",
    "floor", "roof", "wall", "window", "door", "key", "lock", "shower",
    "toilet", "fridge", "accommodation", "homestay", "dormitory",
])
add(1, "place", [
    "street", "road", "avenue", "lane", "drive", "square", "park", "station",
    "airport", "library", "bank", "hospital", "museum", "cinema", "restaurant",
    "cafe", "supermarket", "pharmacy", "office", "centre", "center", "bridge",
    "river", "hill", "reception", "entrance", "exit", "lift", "stairs",
    "basement", "ground", "building", "tower", "hall", "theatre", "theater",
    "church", "market", "beach", "island", "harbour", "harbor", "port",
    "village", "town", "city", "suburb", "countryside",
])
add(1, "direction", [
    "left", "right", "straight", "opposite", "beside", "near", "behind",
    "front", "corner", "junction", "roundabout", "traffic", "crossing",
    "pedestrian", "map", "north", "south", "east", "west", "block",
    "direction", "location", "distance", "mile", "kilometre", "kilometer",
    "sign", "path", "across", "along", "towards", "toward", "past",
])
add(1, "work", [
    "work", "part-time", "full-time", "shift", "manager", "interview",
    "salary", "wage", "experience", "skill", "company", "factory", "shop",
    "customer", "service", "staff", "employer", "employee", "career",
    "profession", "duty", "task", "meeting",
])
add(1, "life", [
    "allergy", "vegetarian", "dentist", "cough", "headache", "medicine",
    "prescription", "temperature", "degree", "sunny", "cloudy", "rainy",
    "windy", "fog", "storm", "menu", "dessert", "waiter", "cash", "credit",
    "sport", "gym", "swimming", "tennis", "football", "member", "beginner",
    "intermediate", "advanced", "level", "hobby", "interest", "prefer",
    "favourite", "favorite", "umbrella", "rain", "snow",
])
add(1, "city", [
    "london", "paris", "sydney", "melbourne", "brisbane", "auckland",
    "wellington", "toronto", "vancouver", "boston", "chicago", "berlin",
    "rome", "madrid", "athens", "cairo", "delhi", "beijing", "shanghai",
    "tokyo", "seoul", "bangkok", "singapore", "dubai", "dublin", "edinburgh",
    "glasgow", "manchester", "birmingham", "oxford", "cambridge", "bristol",
    "cardiff",
], "常见城市拼写，只作训练，不对应任何一套试题的答案。")
add(1, "country", [
    "australia", "canada", "britain", "england", "scotland", "wales",
    "ireland", "france", "germany", "italy", "spain", "japan", "china",
    "india", "egypt", "brazil", "mexico", "sweden", "greece", "portugal",
    "thailand", "korea",
], "常见国家名拼写，只作训练，不对应任何一套试题的答案。")

add(2, "campus", [
    "assignment", "deadline", "essay", "tutorial", "seminar", "lecture",
    "lecturer", "tutor", "professor", "department", "faculty", "module",
    "course", "credit", "enrollment", "enrolment", "scholarship", "tuition",
    "undergraduate", "postgraduate", "diploma", "certificate", "timetable",
    "schedule", "laboratory", "experiment", "workshop", "presentation",
    "handout", "textbook", "chapter", "reference", "bibliography",
    "plagiarism", "extension", "feedback", "draft", "topic", "outline",
    "introduction", "conclusion", "questionnaire", "survey", "data", "graph",
    "chart", "table", "average", "increase", "decrease", "stable",
    "fluctuate", "peak", "trend", "research", "theory", "method", "result",
    "report", "project", "group", "partner", "attendance", "absence",
    "grade", "mark", "score", "exam", "test", "quiz", "notebook",
    "dictionary", "vocabulary", "campus", "college", "university",
])
add(2, "library", [
    "catalogue", "catalog", "borrow", "loan", "renew", "overdue", "fine",
    "journal", "archive", "photocopy", "printer", "silent", "reserve",
    "shelf", "copy", "author", "subject", "article", "newspaper", "magazine",
])
add(2, "transport", [
    "platform", "terminal", "carriage", "coach", "delay", "cancel", "ticket",
    "fare", "passenger", "luggage", "baggage", "destination", "arrival",
    "departure", "gate", "seat", "aisle", "reservation", "booking", "train",
    "bus", "taxi", "bicycle", "bike", "car", "flight", "petrol", "parking",
    "motorway", "highway", "passenger",
])

add(3, "academic", [
    "hypothesis", "methodology", "sample", "participant", "respondent",
    "observation", "qualitative", "quantitative", "significant", "variable",
    "factor", "concept", "evidence", "argument", "claim", "source",
    "citation", "abstract", "summary", "analysis", "compare", "contrast",
    "evaluate", "discuss", "illustrate", "indicate", "suggest", "imply",
    "assume", "conclude", "recommend", "advantage", "disadvantage",
    "solution", "problem", "cause", "effect", "consequence", "impact",
    "benefit", "risk", "strategy", "policy", "approach", "feature", "aspect",
    "issue", "context", "process", "structure", "function", "role",
    "purpose", "finding", "limitation", "implication", "statistic",
    "proportion", "ratio", "majority", "minority", "category", "criteria",
    "criterion", "definition", "example", "detail", "general", "specific",
    "relevant", "appropriate", "accurate", "valid", "reliable",
])
add(3, "admin", [
    "insurance", "registration", "membership", "identification", "document",
    "form", "application", "approve", "reject", "confirm", "postpone",
    "arrange", "appointment", "convenient", "option", "include", "exclude",
    "require", "compulsory", "optional", "minimum", "maximum", "standard",
    "quality", "facility", "equipment", "resource", "access", "security",
    "password", "account", "website", "online", "digital", "fee", "charge",
    "discount", "refund", "receipt", "invoice", "budget", "grant",
])

add(4, "lecture", [
    "erosion", "sediment", "glacier", "habitat", "species", "migration",
    "drought", "irrigation", "agriculture", "crop", "soil", "mineral",
    "volcano", "earthquake", "flood", "coastal", "urban", "rural",
    "population", "density", "infrastructure", "emission", "carbon",
    "renewable", "fossil", "solar", "nuclear", "conservation", "biodiversity",
    "ecosystem", "pollution", "waste", "recycle", "sustainable", "economy",
    "inflation", "unemployment", "income", "tax", "subsidy", "trade",
    "export", "import", "industry", "manufacture", "consumer", "demand",
    "supply", "legislation", "regulation", "government", "election",
    "citizen", "community", "welfare", "poverty", "inequality", "education",
    "healthcare", "nutrition", "diet", "exercise", "disease", "symptom",
    "treatment", "prevention", "vaccine", "psychology", "behaviour",
    "behavior", "attitude", "motivation", "memory", "stress", "sleep",
    "development", "childhood", "gender", "culture", "tradition", "media",
    "advertising", "technology", "innovation", "satellite", "gravity",
    "atom", "molecule", "cell", "gene", "evolution", "extinction", "climate",
    "temperature", "rainfall", "energy",
])

add(5, "advanced", [
    "aquifer", "photosynthesis", "isotope", "catalyst", "polymer",
    "latitude", "longitude", "estuary", "delta", "tributary", "monsoon",
    "permafrost", "deforestation", "desertification", "urbanization",
    "urbanisation", "demographic", "fertility", "mortality", "census",
    "referendum", "bureaucracy", "tariff", "deficit", "surplus", "monopoly",
    "stakeholder", "transparency", "accountability", "curriculum",
    "pedagogy", "literacy", "numeracy", "critique", "paradigm", "empirical",
    "correlation", "longitudinal", "metabolism", "neuron", "hormone",
    "enzyme", "protein", "carbohydrate", "calorie", "pathogen", "epidemic",
    "pandemic", "diagnosis", "prognosis", "rehabilitation", "placebo",
    "genome", "chromosome", "mutation", "tectonic", "archipelago",
    "peninsula", "plateau", "tundra", "indigenous", "colonial", "artefact",
    "artifact", "excavation", "chronology", "manuscript", "inscription",
    "dialect", "bilingual", "metaphor", "narrative", "genre", "aesthetic",
    "ideology", "discourse", "ethics", "philosophy", "logic", "rhetoric",
    "histogram", "median", "probability", "integer", "geometry", "algebra",
    "velocity", "friction", "wavelength", "frequency", "circuit", "voltage",
    "algorithm", "database", "interface", "prototype",
])

CAT_TIP = {
    "personal": "常出现在第一节表格：姓名、国籍、职业等个人信息。",
    "spell": "易错拼写。按音节慢读，再默写一遍。",
    "date": "星期和月份经常要完整拼写，注意大小写。",
    "number": "听力里先记下数字，再核对是否要用英语单词。",
    "home": "租房和住宿场景里的高频答案词。",
    "place": "地图题和表格里的地点、设施。",
    "direction": "方位和路线描述。",
    "work": "求职、排班和同事相关的答案词。",
    "life": "饮食、天气、运动和日常预约里的答案词。",
    "city": "城市名拼写训练，不是任何真题答案列表。",
    "country": "国家名拼写训练，不是任何真题答案列表。",
    "campus": "选课、作业和校园服务场景。",
    "library": "图书馆借还和规章场景。",
    "transport": "交通、订票和延误场景。",
    "academic": "讨论和讲座里的学术名词。做题后把不熟的词拉回复盘。",
    "admin": "申请、预约、费用和会员流程。",
    "lecture": "学科讲座里常见的名词，适合听完后复盘。",
    "advanced": "更高阶讲座词，适合精听时随手加入复盘。",
}

def merged() -> dict[str, dict]:
    """First listing wins; later duplicates are ignored."""
    out: dict[str, dict] = {}
    for word, level, category, extra in ENTRIES:
        if word in out:
            continue
        base = CAT_TIP.get(category, "")
        tip = f"{base}{extra}" if extra else base
        out[word] = {"lv": level, "cat": category, "tip": tip}
    return out

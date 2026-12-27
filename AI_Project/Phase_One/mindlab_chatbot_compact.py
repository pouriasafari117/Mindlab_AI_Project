import ast
import math
import random
import re
import statistics

# Compact, rule-based ELIZA chatbot. It never changes user text or adds artificial delays.
# Each alias is an exact phrase; separate aliases with |.

ALIASES = {
    "football": "football|soccer|premier league|champions league|world cup|fifa|offside|goalkeeper|striker|midfielder|barcelona|real madrid|manchester united|manchester city|arsenal|liverpool|chelsea|messi|ronaldo|mbappe|haaland", "basketball": "basketball|nba|wnba|slam dunk|lebron james|stephen curry", "tennis": "tennis|wimbledon|grand slam|djokovic|nadal|federer|alcaraz", "sports": "rock climbing|volleyball|swimming|boxing|wrestling|running|cycling|badminton|table tennis|cricket|baseball|golf|rugby|ice hockey|gymnastics|karate|judo|taekwondo|surfing|skiing|futsal|snooker|sports",
    "gaming": "video games|video game|gaming|playstation|xbox|nintendo switch|minecraft|fortnite|pubg|valorant|roblox|steam|esports|zelda|dota|overwatch|genshin impact|call of duty|league of legends", "board games": "chess|checkers|backgammon|scrabble|monopoly|board games|go game", "programming": "programming|coding|computer science|python|java|javascript|typescript|c++|c#|golang|rust language|html|css|sql|github|git|vscode|debugging|software development|web development|app development|algorithms|database|frontend|backend", "artificial intelligence": "artificial intelligence|machine learning|deep learning|neural network|neural networks|chatbot|large language model|llm|nlp|natural language processing|computer vision|generative ai|reinforcement learning|prompt engineering|robotics|data science|ai",
    "quantum computing": "quantum computing|quantum computer|quantum algorithm|qubit|qubits", "technology": "technology|computer hardware|computer|laptop|desktop pc|smartphone|mobile phone|android|iphone|windows|linux|debian|ubuntu|macos|hardware|processor|cpu|gpu|graphics card|ram|ssd|monitor|keyboard|headphones|cloud computing|virtual reality|blockchain", "cybersecurity": "cybersecurity|cyber security|ethical hacking|penetration testing|malware|ransomware|phishing|encryption|cryptography|firewall|network security|digital forensics", "social media": "social media|instagram|tiktok|youtube|telegram|discord|reddit|facebook|whatsapp|podcast|podcasts|blogging|influencer",
    "music": "music|song|songs|singing|singer|taylor swift|ed sheeran|the beatles|metallica|guitar|piano|violin|drums|hip hop|rock music|pop music|jazz|classical music|metal music|playlist|album|concert|orchestra|soundtrack|rock|pop|rap|metal|classical", "movies and series": "movie|movies|film|films|cinema|tv show|tv series|television series|sitcom|documentary|actor|actress|director|screenplay|thriller|horror|horror movie|horror movies|science fiction|science fiction film|science fiction movies|sci fi|comedy|comedy movies|marvel|netflix|disney plus", "anime and manga": "anime|manga|manhwa|light novel|cosplay|studio ghibli|one piece|naruto|attack on titan|demon slayer|death note|dragon ball|jujutsu kaisen", "books and writing": "history books|book|books|novel|novels|reading|author|poetry|poem|poet|fiction|nonfiction|biography|autobiography|literature|comic books|writing|writer|short story|creative writing|journaling",
    "food": "food|pizza|burger|sandwich|rice|pasta|noodles|sushi|kebab|curry|salad|dessert|chocolate|ice cream|coffee|tea|restaurant|cuisine|breakfast|lunch|dinner|snack|fruit|vegetables|recipe|meal|ghormeh sabzi|fesenjan|tahdig|ash reshteh|ramen|tacos", "cooking": "cooking|baking|bake|chef|kitchen|homemade food|grilling|roasting|frying|cookbook|meal prep", "travel": "travel|travelling|traveling|trip|japan|tokyo|kyoto|italy|paris|london|canada|iran|shir az|new york|istanbul|rome|spain|switzerland|vacation|holiday|journey|airport|flight|airline|hotel|tourism|backpacking|camping trip|road trip|destination|sightseeing|cruise|passport|hostel|visa", "education": "education|university|college|school|student|study|studying|class|lecture|course|exam|examination|homework|assignment|textbook|research paper|professor|teacher|scholarship",
    "languages": "language learning|learning english|learning spanish|learning french|learning german|english language|spanish language|french language|german language|spanish|french|german|italian|japanese|arabic|chinese|korean|persian|translation|linguistics|vocabulary|grammar|pronunciation", "career": "career|job|workplace|office|coworker|colleague|interview|resume|cv|profession|promotion|work experience|freelancing|remote work|entrepreneurship", "friendship": "friend|friends|friendship|best friend|buddy|companionship", "family": "family|mother|mom|father|dad|parents|sister|brother|siblings|grandmother|grandfather|relatives|cousin",
    "relationships": "relationship|boyfriend|girlfriend|husband|wife|dating|marriage|breakup|partner|romance", "science": "science|scientific research|scientist|experiment|laboratory", "physics": "physics|relativity|thermodynamics|electromagnetism|mechanics|particle physics|astrophysics", "chemistry": "chemistry|chemical reaction|molecule|atom|periodic table|organic chemistry|inorganic chemistry",
    "biology": "biology|genetics|evolution|cell biology|microbiology|biotechnology|anatomy|physiology", "astronomy": "astronomy|space exploration|universe|galaxy|black hole|planet|stars|nasa|telescope|solar system|mars|moon landing", "mathematics": "mathematics|math|algebra|geometry|calculus|statistics|probability|number theory|linear algebra", "animals": "pet|pets|dog|dogs|puppy|cat|cats|kitten|bird|birds|horse|rabbit|hamster|parrot|wildlife|animals",
    "nature": "nature|environment|climate change|global warming|pollution|recycling|deforestation|conservation|forest|ocean|mountains|river|plants|flowers|gardening", "art and design": "art|painting|drawing|illustration|sculpture|graphic design|interior design|fashion design|digital art|craft|artist", "photography": "photography|photograph|photographs|camera|portrait photography|landscape photography|photo editing|videography", "fitness": "fitness|workout|workouts|gym|weightlifting|bodybuilding|strength training|cardio|yoga|pilates|exercise|muscle building",
    "cars and transport": "car|cars|automobile|motorcycle|motorbike|electric vehicle|tesla|toyota|bmw|mercedes|ferrari|porsche|public transport|train|bus|subway", "fashion": "fashion|clothing|clothes|outfit|style|shoes|sneakers|streetwear|makeup|skincare|accessories", "shopping": "shopping|online shopping|buying|bargain|discount|marketplace|store|shopping mall", "finance": "finance|money|budget|budgeting|saving money|bank account|banking|loan|credit card|investment|investing|stocks|economy",
    "history": "history|historical period|ancient egypt|ancient rome|ancient greece|civilization|empire|archaeology", "society": "politics|society|government|election|policy|culture|community|social issue", "hobbies": "hobby|hobbies|crafts|collecting|puzzles|fishing|knitting|woodworking", "wellbeing": "wellbeing|wellness|meditation|mindfulness|stress|relaxation|habits|routine|sleep",
    "weather": "weather|rain|rainy|snow|sunny|cloudy|temperature|storm",
}

FAMILIES = {
    "sports": "football|basketball|tennis|sports", "technology": "programming|artificial intelligence|quantum computing|technology|cybersecurity", "media": "gaming|board games|music|movies and series|anime and manga|books and writing|social media",
    "food": "food|cooking", "learning": "education|languages|career|science|physics|chemistry|biology|astronomy|mathematics|history", "social": "friendship|family|relationships|society",
    "creative": "art and design|photography|fashion", "nature": "animals|nature|weather|gardening", "lifestyle": "travel|shopping|finance|hobbies|wellbeing|fitness|cars and transport",
}

TOPIC_FAMILY = {topic: family for family, topics in FAMILIES.items() for topic in topics.split("|")}

FAMILY_QUESTIONS = {
    "sports": "Do you enjoy {focus} yourself, watching it, or both?", "technology": "What interests you most about {focus}: how it works, what you can build, or its real-world uses?", "media": "What do you enjoy most about {focus}: the ideas, experience, or people involved?",
    "food": "What do you enjoy most about {focus}?", "learning": "What part of {focus} interests you most or are you working on?", "social": "What matters most to you about {focus}?",
    "creative": "What do you most enjoy creating or exploring in {focus}?", "nature": "What do you find most interesting about {focus}?", "lifestyle": "What do you enjoy most about {focus}?",
}
RULES = [(topic, phrase, re.compile(r"(?<![a-z0-9])" + re.escape(phrase).replace(r"\ ", r"[\s-]+") + r"(?![a-z0-9])", re.I))
         for topic, aliases in ALIASES.items() for phrase in aliases.split("|")]

PREFERENCE = re.compile(r"\bi\s+(?:(?:really|usually|often|sometimes|always)\s+)?(?:like|love|enjoy|prefer|hate|dislike|play|watch|follow|read|study|learn|listen to|travel(?:l?ed|ling|ing)?|visit|build|create|use|make|practice|practise|train|cook|draw|paint|photograph|support)\s+(.+)|\bi(?:'m| am)\s+(?:really\s+)?(?:interested in|into|passionate about|a fan of|fascinated by|learning|studying|working on|using|building)\s+(.+)", re.I)
NEGATIVE = re.compile(r"\b(?:don't like|do not like|don't enjoy|do not enjoy|hate|dislike|not interested in|can't stand|cannot stand|tired of|bored with)\b", re.I)
SKIP = re.compile(r"^(?:skip|pass|i don't know|i do not know|not sure|no idea|nothing|never mind|nevermind|forget it|move on|change topic|i'd rather not say)[.! ]*$", re.I)
FOLLOWUP = re.compile(r"^(?:yes|yeah|yep|no|nope|not really|with|because|usually|mostly|sometimes|often|rarely|at|on|in|after|before|both|neither|my friends|my family|it was|that was|we did)\b", re.I)
COMPANY_DETAIL = re.compile(r"\bwith (?:my )?(?:friends|family|teammates)\b", re.I)

def detect_topics(text):
    hits = []
    for topic, phrase, pattern in RULES:
        for match in pattern.finditer(text):
            hits.append((len(phrase), match.start(), match.end(), topic, match.group()))
    hits.sort(key=lambda item: (-item[0], item[1]))
    # Discard short aliases contained inside a more specific phrase (e.g. "computer" in "computer science").
    kept = [hit for hit in hits if not any(other[1] <= hit[1] and hit[2] <= other[2] and other[0] > hit[0] for other in hits)]
    result = []
    for _, _, _, topic, phrase in sorted(kept, key=lambda item: (-item[0], item[1])):
        if topic not in [item[0] for item in result]:
            result.append((topic, phrase))
    return result

def get_focus(text, topic, phrase):
    if topic == "programming":
        language = re.search(r"\b(python|java|javascript|typescript|c\+\+|c#|rust|golang|html|css|sql)\b", text, re.I)
        if language:
            return language.group()
    if topic == "languages":
        language = re.search(r"\b(english|spanish|french|german|italian|japanese|arabic|chinese|korean|persian)\b", text, re.I)
        if language:
            return language.group()
    if topic == "travel":
        place = re.search(r"\b(?:to|in|around|visit)\s+(japan|tokyo|kyoto|italy|paris|london|canada|iran|shir az|new york|istanbul|rome|spain|switzerland)\b", text, re.I)
        if place:
            return place.group(1)
    return phrase.strip() or topic

def remember(memory, topic, focus, interest=False):
    memory.update(topic=topic, focus=focus, turns=0)
    if focus and focus not in memory["history"]:
        memory["history"].append(focus)
    if interest and focus and focus not in memory["interests"]:
        memory["interests"].append(focus)

def continue_topic(text, memory):
    focus = memory["focus"] or memory["topic"]
    memory["turns"] += 1
    if re.search(r"\b(?:friends|teammates|family)\b", text, re.I):
        return f"What do you usually enjoy doing together around {focus}?"
    if re.search(r"\b(?:weekend|weekends|daily|every day|once a week|twice a week)\b", text, re.I):
        return f"What do you enjoy most about {focus}?"
    if memory["turns"] == 1:
        return f"How did you get interested in {focus}?"
    if memory["turns"] == 2:
        return f"Can you share a particular experience with {focus}?"
    memory.update(topic=None, focus=None, turns=0)
    return "We can leave that topic there. What else would you like to talk about?"

# Mathematical engine: safe AST evaluation, separate from conversation memory.
NUM = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)"
MATH_FOLLOWUP = re.compile(r"\b(?:root(?!\s+cause)|sqrt|sin|cos|tan|asin|acos|atan|log|ln|average|mean|median|mode|range|variance|standard deviation|stdev|percent|percentage|increased|decreased)\b|%\s*of\s*(?:that|it)|\b(?:answer|result)\b(?=\s*(?:[?!.]|$))|\b(?:what about|what is|what was|and)\b[^?]*\b(?:that|it|its)\b", re.I)

def math_state(memory):
    return memory.setdefault("math", {"active": False, "result": None, "values": [], "expression": ""})

def classify_input(text, memory):
    low = text.strip().lower(); state = memory.get("math", {"active": False})
    if state["active"] and MATH_FOLLOWUP.search(low): return "math"
    if re.search(r"\b(?:calculate|compute|evaluate)\b", low) and re.search(r"[\d%()+\-*/^]", low): return "math"
    if re.search(r"\b(?:square root|nth root|cube root|standard deviation|average of|mean of|median of|mode of|variance of|pvariance of|pstdev of|range of|percentage|increased by|decreased by)\b|%\s*of|percent\s+of|\b(?:sin|cos|tan)\b[^?]*\b(?:degrees|deg|radians?)\b", low): return "math"
    if re.search(r"(?:\d\s*[-+*/^%]|\d\s*\(|\b(?:sin|cos|tan|asin|acos|atan|ln|log|log10|sqrt|root|mean|average|median|mode|range|variance|stdev|pvariance|pstdev)\s*\(|^\s*(?:what(?:'s| is)?\s+)?[a-z_]\w*\s*\()", low): return "math"
    if re.search(r"\b(?:plus|minus|times|divided by|multiply|divide|over|squared|cubed|square of|cube of|to the power of)\b", low) and re.search(r"\d", low): return "math"
    if re.search(r"\b(?:log base|logarithm of|log of|root of)\b|\b(?:ln|log10)\s+", low): return "math"
    return "conversation"

def format_result(value):
    if isinstance(value, float) and value.is_integer(): return str(int(value))
    return f"{value:.12g}" if isinstance(value, float) else str(value)

def _root(value, degree=2):
    if degree != int(degree) or degree <= 0: raise ValueError("root degree must be a positive integer")
    degree = int(degree)
    if value < 0:
        if degree % 2 == 0: raise ValueError("even root of a negative number")
        return -((-value) ** (1 / degree))
    return value ** (1 / degree)

def _log(value, base=None): return math.log(value) if base is None else math.log(value, base)
def _values(args):
    if len(args) == 1 and isinstance(args[0], (list, tuple)): args = args[0]
    if not args or any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in args): raise ValueError("statistics need numeric values")
    return args
def _stat(function, *args): return function(_values(args))
def _range(*args):
    values = _values(args); return max(values) - min(values)
def _deg(function, value): return function(math.radians(value))
def _inv_deg(function, value): return math.degrees(function(value))

FUNCS = {
    "sqrt": math.sqrt, "root": _root, "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "sin_deg": lambda x: _deg(math.sin, x), "cos_deg": lambda x: _deg(math.cos, x), "tan_deg": lambda x: _deg(math.tan, x),
    "asin": math.asin, "acos": math.acos, "atan": math.atan,
    "asin_deg": lambda x: _inv_deg(math.asin, x), "acos_deg": lambda x: _inv_deg(math.acos, x), "atan_deg": lambda x: _inv_deg(math.atan, x),
    "ln": math.log, "log": _log, "log10": math.log10,
    "mean": lambda *args: _stat(statistics.mean, *args), "average": lambda *args: _stat(statistics.mean, *args),
    "median": lambda *args: _stat(statistics.median, *args), "mode": lambda *args: _stat(statistics.mode, *args),
    "range": _range, "variance": lambda *args: _stat(statistics.variance, *args), "stdev": lambda *args: _stat(statistics.stdev, *args),
    "pvariance": lambda *args: _stat(statistics.pvariance, *args), "pstdev": lambda *args: _stat(statistics.pstdev, *args),
}
BINOPS = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b, ast.Mult: lambda a, b: a * b,
          ast.Div: lambda a, b: a / b, ast.Pow: lambda a, b: a ** b}

def calc_node(node):
    if isinstance(node, ast.Expression): return calc_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool): return node.value
    if isinstance(node, ast.Name) and node.id in {"pi", "e"}: return math.pi if node.id == "pi" else math.e
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        value = calc_node(node.operand); return value if isinstance(node.op, ast.UAdd) else -value
    if isinstance(node, ast.BinOp) and type(node.op) in BINOPS:
        left, right = calc_node(node.left), calc_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 1000: raise ValueError("exponent is too large")
        return BINOPS[type(node.op)](left, right)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FUNCS and not node.keywords:
        return FUNCS[node.func.id](*[calc_node(arg) for arg in node.args])
    if isinstance(node, (ast.List, ast.Tuple)): return [calc_node(item) for item in node.elts]
    raise ValueError("unsupported mathematical expression")

def calc(expression):
    expression = expression.lower().replace("^", "**")
    expression = re.sub(r"\b(sin|cos|tan)\s*\(\s*([^()]+?)\s*radians?\s*\)", r"\1(\2)", expression)
    expression = re.sub(r"\b(sin|cos|tan)\s*\(\s*([^()]+?)\s*(?:degrees|deg)\s*\)", r"\1_deg(\2)", expression)
    expression = re.sub(r"\b(asin|acos|atan)\s*\(\s*([^,()]+?)\s*,\s*(?:degrees|deg)\s*\)", r"\1_deg(\2)", expression)
    expression = re.sub(rf"({NUM})\s*%", r"((\1)/100)", expression)
    expression = re.sub(r"(^|[-+*/^(,])\s*(\d+(?:\.\d*)?|\.\d+)\s*\(", r"\1\2*(", expression)
    result = calc_node(ast.parse(expression, mode="eval"))
    if isinstance(result, bool) or not isinstance(result, (int, float)) or isinstance(result, float) and not math.isfinite(result): raise ValueError("result is not a finite real number")
    return result

def prepare_math(text, state):
    low = text.strip().lower().replace("’", "'")
    if state["active"] and re.search(r"\b(?:that|it|its)\b", low):
        low = re.sub(r"\b(?:that|it|its)\b", format_result(state["result"]), low)
    if state["active"] and not re.search(r"\d", low):
        names = {"average": "mean", "mean": "mean", "median": "median", "mode": "mode", "range": "range", "variance": "variance", "standard deviation": "stdev", "stdev": "stdev"}
        for word, name in names.items():
            if re.search(rf"\b{word}\b", low) and state["values"]: return f"{name}({','.join(format_result(v) for v in state['values'])})"
        if re.search(r"\b(?:square root|sqrt|root)\b", low) and state["result"] is not None: return f"sqrt({format_result(state['result'])})"
    for pattern, name in [(r"\b(?:average|mean)\s+of\s+(.+)", "mean"), (r"\bmedian\s+of\s+(.+)", "median"),
                          (r"\bmode\s+of\s+(.+)", "mode"), (r"\brange\s+of\s+(.+)", "range"),
                          (r"\bvariance\s+of\s+(.+)", "variance"), (r"\bpvariance\s+of\s+(.+)", "pvariance"), (r"\bpstdev\s+of\s+(.+)", "pstdev"), (r"\bstandard deviation\s+of\s+(.+)", "stdev")]:
        match = re.search(pattern, low)
        if match: return f"{name}({match[1].strip(' ?.!')})"
    match = re.search(rf"\bpercentage\s+(increase|decrease)\s+from\s+({NUM})\s+to\s+({NUM})", low)
    if match:
        old, new = match[2], match[3]
        return f"(({new}-{old})/{old})*100" if match[1] == "increase" else f"(({old}-{new})/{old})*100"
    match = re.search(rf"({NUM})\s*(?:%|percent\b)\s+of\s+({NUM})", low)
    if match: return f"(({match[1]})/100)*({match[2]})"
    match = re.search(rf"({NUM})\s+(increased|decreased)\s+by\s+({NUM})\s*(?:%|percent\b)", low)
    if match: return f"({match[1]})*(1{'+' if match[2] == 'increased' else '-'}({match[3]})/100)"
    match = re.search(r"\bsquare root of\s+(.+)", low)
    if match: return f"sqrt({match[1].strip(' ?.!')})"
    match = re.search(rf"\b({NUM})(?:st|nd|rd|th)\s+root of\s+({NUM})", low)
    if match: return f"root({match[2]},{match[1]})"
    match = re.search(rf"\bnth root of\s+({NUM})\s+(?:with|using)\s+(?:n\s*=?\s*)?({NUM})", low)
    if match: return f"root({match[1]},{match[2]})"
    match = re.search(r"\bcube root of\s+(.+)", low)
    if match: return f"root({match[1].strip(' ?.!')},3)"
    match = re.search(r"(?<!square )(?<!nth )(?<!cube )\broot of\s+(.+)", low)
    if match: return f"sqrt({match[1].strip(' ?.!')})"
    match = re.search(rf"\blog(?:arithm)?\s+base\s+({NUM})\s+of\s+({NUM})", low)
    if match: return f"log({match[2]},{match[1]})"
    match = re.search(rf"\blog(?:arithm)?\s+of\s+({NUM})\s+(?:with|using)\s+base\s+({NUM})", low)
    if match: return f"log({match[1]},{match[2]})"
    match = re.search(r"\blog\s+of\s+(.+)", low)
    if match: return f"log({match[1].strip(' ?.!')})"
    match = re.search(r"\bln\s+(?!\()(?:of\s+)?(.+)", low)
    if match: return f"ln({match[1].strip(' ?.!')})"
    match = re.search(r"\blog10\s+(?!\()(?:of\s+)?(.+)", low)
    if match: return f"log10({match[1].strip(' ?.!')})"
    match = re.search(r"\bsquare of\s+(.+)", low)
    if match: return f"({match[1].strip(' ?.!')})**2"
    match = re.search(rf"({NUM})\s+squared\b", low)
    if match: return f"({match[1]})**2"
    match = re.search(r"\bcube of\s+(.+)", low)
    if match: return f"({match[1].strip(' ?.!')})**3"
    match = re.search(rf"({NUM})\s+cubed\b", low)
    if match: return f"({match[1]})**3"
    match = re.search(rf"({NUM})\s+to the power of\s+({NUM})", low)
    if match: return f"({match[1]})**({match[2]})"
    match = re.search(r"\b(sin|cos|tan)\s+(?:of\s+)?(.+?)\s+(degrees|deg|radians?)\b", low)
    if match: return f"{match[1]}{'' if match[3].startswith('rad') else '_deg'}({match[2]})"
    low = re.sub(r"^(?:please\s+)?(?:calculate|compute|evaluate|solve|find|what is|what's|what was|what does)\s+(?:the\s+)?", "", low).strip(" ?.!")
    match = re.fullmatch(r"(?:multiply|times)\s+(.+?)\s+by\s+(.+)", low)
    if match: return f"({match[1]})*({match[2]})"
    match = re.fullmatch(r"divide\s+(.+?)\s+by\s+(.+)", low)
    if match: return f"({match[1]})/({match[2]})"
    low = re.sub(r"\bplus\b", "+", low); low = re.sub(r"\bminus\b", "-", low)
    low = re.sub(r"\b(?:times|multiplied by)\b", "*", low); low = re.sub(r"\bdivided by\b|\bover\b", "/", low)
    return low.strip()

def math_engine(text, memory):
    state = math_state(memory); low = text.strip().lower()
    if state["active"] and re.fullmatch(r"(?:what(?:'s| is| was| about)?\s+)?(?:the\s+)?(?:answer|result)[?.! ]*", low):
        return f"Result: {format_result(state['result'])}"
    try:
        expression = prepare_math(low, state); result = calc(expression)
        values = [calc(v) for v in re.findall(NUM, expression)] if re.match(r"^(?:mean|average|median|mode|range|variance|stdev|pvariance|pstdev)\s*\(", expression) else []
        state.update(active=True, result=result, values=values, expression=expression)
        return f"Result: {format_result(result)}"
    except (ValueError, SyntaxError, ArithmeticError, TypeError, RecursionError, statistics.StatisticsError) as exc:
        state["active"] = False
        return f"I couldn't calculate that: {str(exc) or 'invalid expression'}"

def reply(message, memory):
    if classify_input(message, memory) == "math": return math_engine(message, memory)
    if "math" in memory: memory["math"]["active"] = False
    text, low = message.strip(), message.strip().lower()
    if not text:
        return "What would you like to talk about?"
    if re.fullmatch(r"(?:hi|hello|hey|good morning|good afternoon|good evening)[.! ]*", low):
        return "Hello! What has been on your mind lately?"
    if re.fullmatch(r"(?:bye|goodbye|see you|farewell)[.! ]*", low):
        memory["finished"] = True
        return "Goodbye. Thanks for chatting!"
    if SKIP.fullmatch(text):
        memory.update(topic=None, focus=None, turns=0)
        return "No problem. We can move on. What would you like to discuss instead?"
    if re.search(r"\b(?:what is my name|what's my name)\b", low):
        return f"Your name is {memory['name']}." if memory["name"] else "You have not told me your name yet."
    if re.search(r"\b(?:what do i like|what are my interests)\b", low):
        return "You have mentioned: " + ", ".join(memory["interests"]) + "." if memory["interests"] else "You have not told me your interests yet."
    if re.search(r"\b(?:what have we talked about|what topics did we discuss|remember our topics)\b", low):
        return "We have talked about: " + ", ".join(memory["history"][-8:]) + "." if memory["history"] else "We have not discussed any topics yet."
    name = re.fullmatch(r"my name is\s+(.+)", text, re.I)
    if name:
        memory["name"] = name.group(1).strip(" .!?").title()
        return f"Nice to meet you, {memory['name']}! What are you interested in?"
    # "I play with my friends" is usually a detail about the current activity, not a new topic.
    if memory["topic"] and COMPANY_DETAIL.search(low) and not re.search(r"\b(?:i like|i love|i enjoy|i prefer)\s+(?:my )?(?:friends|family)\b", low):
        return continue_topic(text, memory)
    preference = PREFERENCE.search(text)
    subject = (preference.group(1) or preference.group(2)) if preference else text
    matches = detect_topics(subject)
    if COMPANY_DETAIL.search(low):
        matches = [item for item in matches if item[0] not in {"friendship", "family"}]
    # Feelings take priority over an old topic, so "I am tired" is not treated as a football follow-up.
    feelings = [(r"\b(?:happy|excited|glad|proud|delighted|thrilled)\b", "What happened that made you feel that way?"),
                (r"\b(?:sad|unhappy|upset|lonely|disappointed)\b", "Would you like to tell me what has been making you feel this way?"),
                (r"\b(?:angry|furious|annoyed|irritated|frustrated)\b", "What triggered your frustration?"),
                (r"\b(?:tired|exhausted|sleepy|drained|burned out)\b", "Is it physical tiredness or mental exhaustion?"),
                (r"\b(?:worried|anxious|nervous|afraid|scared|stressed)\b", "What is the main thing you are concerned about?")]
    if not matches and not preference:
        for pattern, answer in feelings:
            if re.search(pattern, low):
                remember(memory, "feelings", "that feeling")
                return answer
    # Unknown interests are kept verbatim instead of being changed or discarded.
    if preference and not matches:
        focus = re.split(r"\b(?:because|but|and then)\b|[,;.!?]", subject, maxsplit=1, flags=re.I)[0].strip()
        remember(memory, "other interest", focus, True)
        return f"What do you enjoy most about {focus}?"
    # Only clear conversational connectors are treated as follow-ups; a short new topic is not.
    if memory["topic"] and not preference and FOLLOWUP.search(low):
        return continue_topic(text, memory)
    if len(matches) > 1 and preference and re.search(r"\band\b", subject, re.I):
        return f"You mentioned both {matches[0][0]} and {matches[1][0]}. Which would you like to discuss first?"
    if matches:
        topic, phrase = matches[0]
        focus = get_focus(subject, topic, phrase)
        remember(memory, topic, focus, bool(preference and not NEGATIVE.search(text)))
        if NEGATIVE.search(text):
            return f"What is it about {focus} that you do not enjoy?"
        if topic == "football" and focus.lower() in {"football", "soccer"}:
            if re.search(r"\bplay(?:ing)?\b", text, re.I):
                return "How often do you play football, and where do you usually play?"
            if re.search(r"\bwatch(?:ing)?\b", text, re.I):
                return "Which team or competition do you most enjoy watching?"
            return "Do you enjoy playing football or watching matches?"
        if topic == "football":
            if re.search(r"\bsupport(?:ing)?\b", text, re.I):
                return f"How long have you supported {focus}?"
            return f"What interests you most about {focus}: its history, players, or playing style?"
        if topic == "music" and re.search(r"\bplay(?:ing)?\b", text, re.I) and focus.lower() not in {"music", "song", "songs"}:
            return f"How long have you been playing the {focus}, and what do you enjoy about it?"
        if topic == "music" and focus.lower() not in {"music", "song", "songs"}:
            return f"What do you enjoy most about {focus}: its sound, lyrics, or the way it makes you feel?"
        if topic == "music":
            return "What kind of music do you usually listen to?"
        if topic == "food" and focus.lower() == "food":
            return "What kind of food do you enjoy most?"
        if topic == "travel" and focus.lower() not in {"travel", "travelling", "traveling", "trip"}:
            return f"What attracts you most to {focus}: its culture, food, history, or scenery?"
        if topic == "movies and series" and focus.lower() not in {"movie", "movies", "film", "films", "cinema"}:
            return f"What do you enjoy most about {focus}: the story, characters, or atmosphere?"
        if topic == "movies and series":
            return "Which movie or series genres do you enjoy most?"
        if topic == "books and writing":
            return "What kind of books or writing do you enjoy most?"
        if topic == "languages":
            return f"What are you focusing on in {focus}: speaking, listening, grammar, or vocabulary?"
        if topic == "programming" and focus.lower() == "computer science":
            if re.search(r"\b(study|studying|learn|learning)\b", text, re.I):
                return "Which part of computer science are you studying: programming, algorithms, systems, or AI?"
            return "Which area of computer science interests you most?"
        if topic == "programming" and focus.lower() in {"python", "java", "javascript", "typescript", "c++", "c#", "rust", "golang", "html", "css", "sql"}:
            return f"What are you currently building or learning with {focus}?"
        if topic == "history" and focus.lower() != "history":
            return f"What interests you most about {focus}: daily life, important events, or historical figures?"
        if topic == "artificial intelligence":
            return f"Which part of {focus} interests you most: how it works, what it can do, or its limitations?"
        if topic == "gaming":
            return f"What do you enjoy most about {focus}: the story, challenge, creativity, or playing with others?" if focus not in {"gaming", "video game", "video games"} else "What kinds of games do you enjoy most?"
        if topic == "board games":
            return f"Do you usually play {focus} online, face to face, or both?"
        if topic == "quantum computing":
            return "Are you more curious about quantum algorithms, qubits, or possible applications?"
        if topic == "sports" and focus.lower() == "rock climbing":
            return "What do you enjoy most about rock climbing: the physical challenge, problem-solving, or being outdoors?"
        family = TOPIC_FAMILY.get(topic, "lifestyle")
        return FAMILY_QUESTIONS[family].format(focus=focus)
    if memory["topic"] and FOLLOWUP.search(low):
        return continue_topic(text, memory)
    memory.update(topic=None, focus=None, turns=0)
    fallbacks = [f'You mentioned "{text[:70]}". What would you most like to tell me about it?',
                 f'What is the most interesting part of "{text[:70]}" for you?']
    return random.choice(fallbacks)

def main():
    print("MINDLAB ELIZA-style Chatbot")
    name = input("What should I call you? (Enter to skip) ").strip()
    memory = {"name": name, "topic": None, "focus": None, "history": [], "interests": [], "turns": 0, "finished": False}
    print("Bot:", f"Hello {name}! What would you like to talk about?" if name else "Hello! What would you like to talk about?")
    while not memory["finished"]:
        try:
            print("Bot:", reply(input("You: "), memory))
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break

if __name__ == "__main__":
    main()

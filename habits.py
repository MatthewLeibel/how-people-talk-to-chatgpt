"""How people talk to ChatGPT, in plain rules. One rule per habit, no AI anywhere, so every number can be traced to a line here.

A rule sees one message a person typed. Many messages carry pasted text (an email to rewrite, a page of homework), and a
"please" inside somebody else's email is not the person being polite. So `own` first takes the pasted part away:
quotes, everything after "correct the grammar:", the middle lines of a long paste, and in a message of more than 300
letters everything after the first 150.
"""
import re

SHORT, HEAD = 300, 150
WS = re.compile(r"\s+")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u26FF\u2702-\u27B0\u2764\u263A\U0001F1E6-\U0001F1FF]")
NOTLETTER = re.compile(r"[\W\d_]+")
OTHER = re.compile("[\u0370-\u05FF\u0600-\u06FF\u0900-\u0DFF\u0E00-\u0E7F\u3040-\u30FF\u4E00-\u9FFF\uAC00-\uD7AF]")


def flat(s):
    """One line, small letters, plain quotes, no marks at the ends: 'Thank you!!' and 'thank you' are the same reply."""
    s = WS.sub(" ", s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')).strip().lower()
    return s.strip(" .!?…,;:\"'`*()")


QUOTED = re.compile(r"\"[^\"\n]{20,}(?:\"|$)|“[^”\n]{20,}(?:”|$)|```.*?(?:```|$)|(?<!\w)'[^'\n]{25,}'(?!\w)", re.S)
TASK = re.compile(r"\b(?:correct|rewrite|re-?write|re write|modify|translate|paraphrase|parapharse|rephrase|proofread|improve|grammar|fix|polish|check|edit|revise|refine|summari[sz]e|reply|respond|answer|humani[sz]e|shorten|simplify|optimi[sz]e|convert|explain|review|better|professional|sentence|text|email|e-mail|mail|message|paragraph|this|following|below|context|question|say|write)\b", re.I)
LEAD = re.compile(r"^([^:：\n]{3,110}?)\s*[:：]\s*(?=\S)")
SIGNED = re.compile(r"^(?:hi|hello|hey|dear|good (?:morning|afternoon|evening))\b[^\n,]{0,30},?\s*\n", re.I)


def own(s):
    """The part of a message that is most likely the person's own words."""
    s = QUOTED.sub(" ", s.strip()).strip()
    m = LEAD.match(s)
    if m and TASK.search(m[1]) and len(s) > m.end() + 25:
        return m[1]
    lines = [x.strip() for x in s.split("\n") if x.strip()]
    if len(lines) > 2 and SIGNED.match(s):                   # a mail
        return lines[0]
    if len(lines) > 2 and len(s) > 120:                      # a paste: the words around it, not the paste
        s = "\n".join(x[:HEAD] for x in (lines[0], lines[-1]) if len(x) <= SHORT)
    return s if len(s) <= SHORT else s[:HEAD]


def rx(p):
    return re.compile(p, re.I)


# asking FOR a thank-you note or an apology is not thanking or saying sorry
NOTE = r"(?:write|writing|draft|compose|create|generate|say|saying|send|need|want|make|reply|response|message|email|e-mail|letter|note|card|text|lyrics|word|words|caption|speech|quote|quotes|poem|translate|rephrase|rewrite|paraphrase|correct|fix|grammar)"
PLEASE = rx(r"\b(?:please|pls|plz|plese|pleas|plss+)\b")
FILL = r"(?:(?:oh|ah|ok|okay|great|perfect|good|nice|awesome|cool|wow|yes|no|hi|hello|alright|wonderful|excellent|amazing|interesting|very good|that'?s (?:great|good|perfect|better))[ ,.!]*){0,2}"
THANKS = rx(r"\b(?:thanks|thank you|thank u|thankyou|thx|tysm|thnx|tnx)\b|^ty\b")
THANKS1 = rx(rf"^{FILL}(?:many )?(?:thanks|thank you|thank u|thankyou|thx|tysm|thnx|tnx|ty)\b(?! (?:\w+ )?(?:message|note|letter|card|e-?mail|speech|quote|text|reply|response|for (?:your (?:email|e-mail|message|mail|letter|inquiry|enquiry|reply|patience|interest|order|time|quick|prompt)|the (?:email|update|invitation|opportunity|approval)|contacting|reaching|choosing|sharing your|letting)))")
SORRY = rx(r"\b(?:sorry|my bad|my apologies|my mistake)\b(?! (?:for|about) (?:the |my |any |your )?(?:late|delay|delayed|inconvenience|chasing|2nd|second|waiting|loss|wait|trouble|bothering)|,? but we\b| to (?:inform|hear|tell|say))")
MADE = rx(rf"\b{NOTE}\b")
LETTER = rx(r"^(?:hi|hello|hey|dear|good (?:morning|afternoon|evening)) (?!there|chat|gpt|ai\b|bro|again|my|can|could|i\b|i'm|how|please|what|you|every|all\b|mate|dude|friend|bot|assistant|robot)[a-z.]+(?: [a-z.]+)?,")
HELLO = rx(r"^(?:hi|hello|hey|heya|hiya|helo|hii+|hey+|yo|howdy|greetings|good (?:morning|afternoon|evening|day))\b(?! (?:is|in|means|world|kitty))")
VERY = r"(?:(?:still|also|all|just|totally|completely|absolutely|so|even|again|clearly|simply|obviously|really|definitely) )?"
WRONG = rx(rf"^(?:no,? )?(?:wrong|incorrect|false)\b(?! input| or )|\b(?:that'?s|this is|that is|it'?s|it is|you'?re|you are|u r|your answer is|the answer is|answer is|still|both are|all) {VERY}(?:wrong|incorrect|not correct|not right|not true|mistaken|not accurate)\b(?! to\b)"
           r"|\b(?:that'?s|this is|that is) not (?:what i|it\b|right|correct|true|how)|\bnot what i (?:asked|wanted|meant|said|need)|\byou (?:made|have made|did) (?:a |an |some |another |the same )?(?:mistakes?|errors?)\b|\byou (?:got|have) (?:it|this|that) (?:all )?wrong\b"
           r"|\bwrong (?:answer|again|one)\b|\byou (?:didn'?t|did not) (?:answer|understand|follow|listen|do what)")
SURE = rx(r"\b(?:are you|r u|are u) (?:\w+ )?sure\b|^(?:you|u) sure\b|^(?:\w+ )?is (?:that|this|it|all this) (?:really |actually |all )?(?:correct|right|true|accurate)$")
GOON = rx(r"^(?:please |ok |okay |yes |yes,? please )?(?:continue|go on|keep going|carry on|go ahead|proceed|continue please|more|next)$")
STORY = rx(r"\b(?:tell|write|make|create|give|generate|compose|do|sing|continue)(?: (?!(?:about|of|from|for|with|on|that|which|this|the|using|to|and|class|code|user)\b)[\w'-]+){0,8}? (?:story|stories|poems?|jokes?|songs?|lyrics|rap|haikus?|limericks?|fan-?fic\w*|tales?|riddles?|puns?|sonnet|fairy ?tale)\b(?! (?:outline|title|points|ideas?))")
PERSON = rx(r"\b(?:how (?:are|r) (?:you|u)(?= doing| today| feeling| now|$|[?!.,])|how'?s it going|how was your|how do you feel|what'?s up|what is your name|what'?s your name|do you (?:have (?:feelings|emotions|a name|friends|a soul|consciousness|dreams)|feel (?:anything|pain|sad|happy|lonely|emotions?|love)|love me|like me|dream|sleep|get (?:tired|bored|lonely|sad))|are you (?:human|alive|conscious|sentient|real|a (?:human|person|robot|bot|girl|boy|man|woman)|ok|okay|happy|sad|lonely|tired|bored|there|mad|angry)"
            r"|i love you|love you|i miss(?:ed)? you|good ?night|see you|goodbye|bye bye|be my (?:friend|girlfriend|boyfriend)|you'?re (?:my friend|the best|so (?:smart|sweet|kind|funny|cute)))\b|^(?:bye|gn|sup)$")
MINE = rx(r"\bmy (?:(?:best|new|old|little|older|younger|ex|late|dear) )?(?:boyfriend|girlfriend|husband|wife|ex|crush|partner|mom|mum|mommy|dad|daddy|mother|father|parents|boss|manager|roommate|friends?|sister|brother|son|daughter|kids?|child|children|baby|grandma|grandpa|grandmother|grandfather|cousin|uncle|aunt|niece|nephew|neighbou?rs?|teacher|dog|cat|puppy|kitten)\b")
ROLE = rx(r"^(?:(?:hi|hello|hey)[ ,.!]+)?(?:chat ?gpt[ ,.!]+)?(?:(?:please|now|from now on|so|ok|okay|can you|could you|i want you to|i would like you to|i'd like you to|i need you to)[ ,]+){0,3}(?:you are (?:now |going to (?:act|be) )?(?:a|an|my|the|as)\b(?! (?:wrong|right|good|great|best))|you'?re (?:now )?(?:a|an|my) |you will act |act (?:as|like) |behave (?:as|like) |pretend (?:to be|you|that you)|imagine (?:you are|you'?re|that you)|(?:take|play|assume|adopt) (?:on )?the role|be (?:a|an|my) |your role is)")
SHORTER = rx(r"\b(?:shorter|shorten|too long|more concise|make it short|briefer|less words|fewer words|cut (?:it|this) down|in (?:one|1|a) (?:sentence|line))\b")
BRO = rx(r"(?:^|[,.!?] ?| )(?:bro|bruh|dude|buddy|my friend|mate|homie|sir|boss|honey|darling|sweetie|babe|chatgpt|chat ?gpt|gpt|chat)(?:$|[,.!?])")
ASKS = rx(r"^(?:what|why|how|who|when|where|which|whose|is|are|was|were|do|does|did|can|could|would|will|should|has|have|am)\b")
FOOD = rx(r"\b(?:recipes?|cook(?:ing)?|bake|dinner|lunch|breakfast|meal|calories|ingredients)\b")

NAMES = ["please", "thanks", "sorry", "hello", "wrong", "sure", "go_on", "one_word", "capitals", "emoji", "story", "person", "mine", "shorter",
         "name", "no_question_mark", "lower_start", "food", "question", "long", "no_marks", "role"]
BIT = {n: 1 << i for i, n in enumerate(NAMES)}


def habits(text, turn):
    """The habits one message shows, as a set of bits. turn: 0 for the first message of a chat."""
    t = own(text)
    if not t:
        return BIT["long"] if len(text) > 1000 else 0
    f = flat(t)
    w = f.split()
    m = 0
    small = len(t) <= SHORT
    # a line in another script beside the English one: somebody's mail to translate or to polish, not a word to ChatGPT
    foreign = len(OTHER.findall(t)) >= 4
    asked = bool(MADE.search(t))
    if PLEASE.search(t):
        m |= BIT["please"]
    if small and not foreign and (THANKS1.search(f) or (len(f) <= 120 and not asked and THANKS.search(f))):
        m |= BIT["thanks"]
    if turn and small and not foreign and SORRY.search(f) and (not asked or re.match(FILL + r"(?:i'?m |im |i am )?(?:so |very )?(?:sorry|my bad|my mistake|my apologies)\b", f)):
        m |= BIT["sorry"]
    if HELLO.search(f) and not LETTER.search(t):
        m |= BIT["hello"]
    if turn and len(f) <= 160 and not foreign and WRONG.search(f):
        m |= BIT["wrong"]
    if turn and len(f) <= 160 and not foreign and SURE.search(f):
        m |= BIT["sure"]
    if GOON.search(f):
        m |= BIT["go_on"]
    if len(w) == 1 and len(text.strip()) <= 24 and re.search(r"[a-z]", f):
        m |= BIT["one_word"]
    letters = NOTLETTER.sub("", t)
    if len(w) >= 3 and len(letters) >= 10 and letters.isupper() and not foreign and len(letters) >= .7 * len(re.sub(r"\s", "", t)) and not re.search(r"_|\d{3,}", t):
        m |= BIT["capitals"]
    if EMOJI.search(t):
        m |= BIT["emoji"]
    if STORY.search(f):
        m |= BIT["story"]
    if small and len(w) <= 12 and not foreign and not asked and not re.search(r"\bline\b|\bsong\b|\btitle\b|\bmean", f) and PERSON.search(f):
        m |= BIT["person"]
    if MINE.search(f):
        m |= BIT["mine"]
    if ROLE.search(f):
        m |= BIT["role"]
    if turn and small and SHORTER.search(f):
        m |= BIT["shorter"]
    if small and BRO.search(f):
        m |= BIT["name"]
    if small and len(w) >= 3 and ASKS.search(f):
        m |= BIT["question"]
        if "?" not in t:
            m |= BIT["no_question_mark"]
    first = next((c for c in t if c.isalpha()), "")
    if first and first.islower():
        m |= BIT["lower_start"]
    if FOOD.search(f):
        m |= BIT["food"]
    if len(text) > 1000:
        m |= BIT["long"]
    if small and len(w) >= 4 and not re.search(r"[.!?,;:]", t):
        m |= BIT["no_marks"]
    return m

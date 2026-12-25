"""Who wishes ChatGPT a merry Christmas? Two Christmases in WildChat-4.8M: 18 December to 7 January of 2023/24 and 2024/25.

    python holidays.py

1. Everybody who wrote in those days, in any language, from a real browser. A person: the same scrambled address, the same
   kind of browser, the same language setting, the same winter.
2. Without programs that come back with a new address every time: when four or more "people" begin a first message with the
   same 40 letters, that beginning is a program's, and whoever has nothing else is left out.
3. Among the rest, everybody who wrote about a wish, a card, a toast or a greeting for these holidays (WISH, below).
4. Those were read one by one and sorted by Claude, an AI. Nobody has checked it a second time. The ids of the chats are in
   results/holidays.json, so anybody can.

Prints numbers only, never what somebody wrote.
"""
import collections
import json
import multiprocessing
import pathlib
import re

import pyarrow.parquet as pq

from count import BROWSER, ROBOT, browser, fetch, h64
from habits import flat

PARTS = (15, 16, 56, 57, 58)          # the files that hold these days
SHARED = 4                            # so many "people" with the same beginning are a program
DAY = re.compile(r"new ?year|christmas|x-?mas|\bholidays\b|season'?s greetings|yuletide|\bnoel\b|hanukkah|chanukah|с праздник|наступающ|нов(?:ый|ого|ому|ом|ым) год|новогод|рождеств|año nuevo|navidad|nochebuena|nochevieja|felices fiestas|fin de año|\bnatal\b|ano novo|boas festas|réveillon|noël|noel\b|bonne année|nouvel an|bonnes fêtes|fêtes de fin|fin d'année|weihnacht|heiligabend|silvester|neues? jahr|neujahr|jahreswechsel|guten rutsch|frohes fest|natale|capodanno|buon anno|anno nuovo|buone feste|yeni yıl|mutlu yıllar|yılbaşı|nowy rok|nowego roku|święt|sylwest|wesołych|kerst|nieuw ?jaar|fijne feestdagen|jul\b|nytt år|圣诞|聖誕|新年|元旦|跨年|节日快乐|節日快樂|クリスマス|年賀|あけまし|よいお年|正月|크리스마스|성탄|새해|연말|giáng sinh|noel|năm mới|tahun baru|عيد الميلاد|السنة الجديدة|عام جديد|سنة جديدة|كل عام|رأس السنة|سال نو|کریسمس|नववर्ष|नया साल|क्रिसमस|คริสต์มาส|ปีใหม่|Χριστούγεννα|vánoc|nový rok|karácsony|boldog új|crăciun|an nou|різдв|новим роком|נובי|שנה חדשה|חג המולד", re.I)
WISH = re.compile(r"(?:merry|happy|have a|enjoy|good|warm)[^.!?\n]{0,18}(?:christ?mas|x-?mas|new ?year|holidays?)|season'?s greetings|(?:christ?mas|x-?mas|new ?year|holiday)\w*'?s?[^.!?\n]{0,30}(?:wish|greet|card|message|letter|email|mail|note|toast|speech|post|caption|poem|sms|text)|(?:wish|greet|card|message|letter|email|mail|note|toast|speech|post|caption|poem|sms)\w*[^.!?\n]{0,40}(?:christ?mas|x-?mas|new ?year|holiday)|поздрав|открытк|тост|пожелани|с (?:наступ\w+ )?(?:нов\w+ год|рождеств)|с наступающ|felicit|feliz (?:navidad|año|natal|ano)|felices fiestas|boas festas|(?:mensa\w+|tarjeta|cart[ãa]o|carta|deseos?|votos)[^.!?\n]{0,40}(?:navid|natal|año|ano novo|fiestas)|joyeu\w* no[ëe]l|bonne ann|bonnes f[êe]tes|v[œo]e?ux|souhait|frohe\w* (?:weihn|fest|neue)|(?:weihn|neujahr|silvester)\w*(?:gr[uü]|karte|w[uü]nsch|brief|post|gedicht|rede)|guten rutsch|gutes neues|新年快|新年好|圣诞快|聖誕快|元旦快|节日快乐|祝福|贺卡|賀卡|年賀|クリスマスカード|あけまし|明けまし|よいお年|良いお年|새해 (?:복|인사)|메리 ?크리|크리스마스 ?(?:카드|편지|인사|즐겁)|편지|mutlu (?:y[ıi]l|noel)|yeni y[ıi]l (?:mesaj|kutla|tebrik)|kutlama|buon natale|buon anno|buone feste|auguri|[żz]yczeni|weso[łl]ych|selamat (?:natal|tahun)|ucapan|chúc|thiệp|prettige (?:kerst|feest)|fijne (?:kerst|feest)|gelukkig nieuw|kerst(?:wens|kaart|groet)|god jul|gott nytt|عام سعيد|تهنئ|كل عام|سال نو|تبریک|کریسمس مبارک|привітан", re.I)


def chats(path):
    f = pq.ParquetFile(path)
    want = {"content", "role", "hashed_ip", "user-agent", "accept-language"}
    paths = [f.metadata.schema.column(i).path for i in range(f.metadata.num_columns)]
    cols = [x for x in paths if x.startswith("conversation.") and x.rsplit(".", 1)[1] in want] + ["timestamp", "conversation_hash"]
    for g in range(f.num_row_groups):
        for batch in f.iter_batches(batch_size=256, row_groups=[g], columns=cols):
            yield from batch.to_pylist()


def one(part):
    p = fetch(part, "files")
    people, wishes = collections.defaultdict(set), collections.defaultdict(list)
    for row in chats(p):
        t = row["timestamp"]
        if not ((t.month == 12 and t.day >= 18) or (t.month == 1 and t.day <= 7)):
            continue
        conv = row["conversation"] or []
        me = next((m for m in conv if m["role"] == "user"), None)
        head = (me or {}).get("header") or {}
        if not me or not BROWSER.match(head.get("user-agent") or "") or ROBOT.match(me["content"] or ""):
            continue
        who = h64(f"x|{me['hashed_ip']}|{browser(head.get('user-agent'))}|{head.get('accept-language')}")
        winter = t.year if t.month == 12 else t.year - 1
        first = flat(me["content"] or "")
        people[who, winter].add(h64(first[:40]) if len(first) > 40 else 0)
        said = [m["content"] or "" for m in conv if m["role"] == "user"]
        if any(DAY.search(x[:1500]) for x in said) and any(WISH.search(" ".join(m["content"][:420].split())) for m in conv[:16] if m["role"] == "user" and m["content"]):
            wishes[who].append(row["conversation_hash"])
    p.unlink()
    return dict(people), dict(wishes)


def main():
    pathlib.Path("files").mkdir(exist_ok=True)
    people, wishes = collections.defaultdict(set), collections.defaultdict(list)
    with multiprocessing.get_context("spawn").Pool(2) as pool:
        for a, b in pool.imap_unordered(one, PARTS):
            for k, v in a.items():
                people[k] |= v
            for k, v in b.items():
                wishes[k] += v
    share = collections.Counter(b for v in people.values() for b in v if b)
    real = {k for k, v in people.items() if any(not b or share[b] < SHARED for b in v)}
    winters = collections.Counter(w for _, w in real)
    who = {w for w, _ in real}
    asked = {w: v for w, v in wishes.items() if w in who}
    print("people", len(real), {f"{w}/{(w + 1) % 100}": n for w, n in sorted(winters.items())}, "| programs left out", len(people) - len(real))
    print("wrote about a holiday wish", len(asked))
    ids = {i for v in asked.values() for i in v}
    r = json.loads(pathlib.Path("results/holidays.json").read_text())
    for name, some in r["chats"].items():
        print(f"{name}: {len(some)}, found again here: {sum(i in ids for i in some)}")


if __name__ == "__main__":
    main()

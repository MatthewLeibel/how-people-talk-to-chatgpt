"""Step 1: read one file of WildChat-4.8M and write down which habits each message shows. The words themselves are not kept.

    python count.py --part 7 --out out [--salt anything] [--samples samples.json]

What counts as a person: the same scrambled address, the same browser and the same language setting. Only chats in
English from a real browser are read. The scrambled address is scrambled once more with a salt that is thrown away.
"""
import argparse
import collections
import hashlib
import json
import pathlib
import random
import re
import time
import urllib.request

import pyarrow as pa
import pyarrow.parquet as pq

from habits import BIT, NAMES, flat, habits
from places import zone_of

URL = "https://huggingface.co/datasets/allenai/WildChat-4.8M/resolve/main/data/train-{:05d}-of-00086.parquet"
ROBOT = re.compile(r"^\s*(?:User|Assistant|System|Human|AI|Bot)\s?:", re.I)      # another program's wrapping around the words
ROUTINE = {"hi, how are you", "say this is a test", "test", "hello, how are you"}      # what programs send to see whether the site is up
BROWSER = re.compile(r"Mozilla/5\.0 \((?:Windows|Macintosh|X11|iPhone|iPad|Linux; Android)")
KEEP = 20                      # the last messages kept per person and quarter: every number is taken from equal windows


def browser(ua):
    """The kind of browser without its version, which changes every few weeks."""
    return re.sub(r"[\d._]+", "", ua or "")


def h64(s):
    return int.from_bytes(hashlib.blake2b(s.encode("utf-8", "replace"), digest_size=8).digest(), "big", signed=True)


def fetch(part, folder):
    p = pathlib.Path(folder) / f"part-{part:05d}.parquet"
    if p.exists():
        return p
    for k in range(6):
        try:
            with urllib.request.urlopen(URL.format(part), timeout=60) as r, p.open("wb") as f:
                while True:
                    c = r.read(1 << 22)
                    if not c:
                        return p
                    f.write(c)
        except Exception as e:                  # the site is busy when many files start together
            err = e
            time.sleep(5 * (k + 1))
    raise err


def chats(path):
    f = pq.ParquetFile(path)
    paths = [f.metadata.schema.column(i).path for i in range(f.metadata.num_columns)]
    want = {"content", "role", "hashed_ip", "user-agent", "accept-language", "country", "state", "timestamp"}
    cols = [x for x in paths if x.startswith("conversation.") and x.rsplit(".", 1)[1] in want] + ["language", "timestamp"]
    for g in range(f.num_row_groups):
        for batch in f.iter_batches(batch_size=256, row_groups=[g], columns=cols):
            yield from batch.to_pylist()


def read(path, salt, samples=0, seed=1):
    people = collections.defaultdict(list)      # (person, quarter) -> messages
    said, first = collections.defaultdict(set), collections.defaultdict(set)
    opens, sizes = collections.defaultdict(set), collections.Counter()
    seen = collections.Counter()
    pick = {n: [] for n in NAMES}
    rnd = random.Random(seed)
    k = collections.Counter()
    for row in chats(path):
        seen["chats"] += 1
        conv = row["conversation"] or []
        me = next((m for m in conv if m["role"] == "user"), None)
        if not me:
            continue
        head = me.get("header") or {}
        if not BROWSER.match(head.get("user-agent") or ""):
            continue
        seen["real browser"] += 1
        if row["language"] != "English":
            continue
        seen["english"] += 1
        if ROBOT.match(me["content"] or ""):
            continue
        seen["typed by a person"] += 1
        who = h64(f"{salt}|{me['hashed_ip']}|{browser(head.get('user-agent'))}|{head.get('accept-language')}")
        place = zone_of(me.get("country"), me.get("state"))
        turn = 0
        for i, m in enumerate(conv):
            if m["role"] != "user":
                continue
            text = m["content"] or ""
            if not text.strip():
                continue
            nxt = conv[i + 1] if i + 1 < len(conv) else {}
            when = nxt.get("timestamp") or row["timestamp"]
            b = habits(text, turn)
            f = flat(text)
            seen["messages"] += 1
            hour = when.replace(tzinfo=UTC).astimezone(place[1]).hour if place[1] else 255
            people[(who, when.year * 10 + (when.month + 2) // 3)].append(
                (int(when.timestamp()), turn, b, h64(f), min(len(text), 1 << 30), hour, me.get("country") or "", me.get("state") or "", h64(f[:40])))
            if samples:
                WINDOWS[who].append((int(when.timestamp()), turn, text[:90]))
            if len(f) <= 40 and f and len(f.split()) <= 6:
                (said if turn else first)[f].add(who)
            if not turn and f not in ROUTINE:
                w = f.replace(",", "").split()
                opens[" ".join(w[:1])[:24]].add(who)
                if len(w) > 1:
                    opens[" ".join(w[:2])[:30]].add(who)
                    if len(w) > 2:
                        opens[" ".join(w[:3])[:40]].add(who)
                sizes[min(len(text), 5000) // 10 * 10] += 1
            if samples:
                for n in NAMES:
                    if b & BIT[n]:
                        k[n] += 1
                        s = {"text": text[:220], "turn": turn}
                        if len(pick[n]) < samples:
                            pick[n].append(s)
                        elif rnd.random() < samples / k[n]:
                            pick[n][rnd.randrange(samples)] = s
            turn += 1
    return people, said, first, seen, pick, k, opens, sizes


WINDOWS = collections.defaultdict(list)     # filled only when samples are read by hand


from zoneinfo import ZoneInfo  # noqa: E402
UTC = ZoneInfo("UTC")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--part", type=int, nargs="+", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--salt", default="none")
    a.add_argument("--samples", default="")
    o = a.parse_args()
    out = pathlib.Path(o.out)
    out.mkdir(parents=True, exist_ok=True)
    for part in o.part:
        t0 = time.time()
        p = fetch(part, out)
        t1 = time.time()
        people, said, first, seen, pick, k, _, _ = read(p, o.salt, 70 if o.samples else 0)
        rows = [(who, q, *m, i) for (who, q), ms in people.items() for i, m in enumerate(sorted(ms, key=lambda m: m[:2])[-KEEP:])]
        cols = ["who", "quarter", "at", "turn", "habits", "same", "letters", "hour", "country", "state", "start", "n"]
        many = [(who, q, len(ms)) for (who, q), ms in people.items()]
        pq.write_table(pa.table({c: pa.array([r[i] for r in rows]) for i, c in enumerate(cols)}), out / f"messages-{part:05d}.parquet", compression="zstd")
        pq.write_table(pa.table({"who": [r[0] for r in many], "quarter": [r[1] for r in many], "sent": [r[2] for r in many]}), out / f"people-{part:05d}.parquet", compression="zstd")
        words = [(w, 1, len(s)) for w, s in said.items() if len(s) >= 5] + [(w, 0, len(s)) for w, s in first.items() if len(s) >= 5]
        pq.write_table(pa.table({"text": [w[0] for w in words], "later": [w[1] for w in words], "people": [w[2] for w in words]}), out / f"words-{part:05d}.parquet", compression="zstd")
        (out / f"seen-{part:05d}.json").write_text(json.dumps(seen))
        if o.samples:
            pathlib.Path(o.samples).write_text(json.dumps({"pick": pick, "hits": k, "seen": seen,
                "chats": [sorted(v)[-20:] for v in list(WINDOWS.values()) if len(v) >= 20][:60]}, ensure_ascii=False))
        p.unlink()
        print(part, dict(seen), "kept", len(rows), "messages of", len({r[0] for r in many}), "people | download", round(t1 - t0), "s, read", round(time.time() - t1), "s", flush=True)


if __name__ == "__main__":
    main()

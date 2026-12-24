"""Read all 86 files of WildChat-4.8M and count how people talk to ChatGPT. Everything per person stays in memory; only counts are written.

    python run.py --out results [--parts 0-85] [--workers 4] [--quiz please,thanks,...]

A person: the same scrambled address, the same browser, the same language setting, in the same three months.
A window: the last 20 different messages of one person. One window per person, so nobody counts twice.
"""
import argparse
import collections
import json
import multiprocessing
import pathlib
import statistics
import time

from habits import BIT, NAMES

NIGHT = 1 << len(NAMES)
POLITE = NIGHT << 1
ALL = NAMES + ["night", "polite"]
BITS = {**BIT, "night": NIGHT, "polite": POLITE}


def one(job):
    from count import fetch, read
    part, folder = job
    p = fetch(part, folder)
    people, said, first, seen, _, _, opens, sizes = read(p, "x")
    p.unlink()
    return part, {k: sorted(v)[-60:] for k, v in people.items()}, {k: v for k, v in said.items() if len(v) > 1}, {k: v for k, v in first.items() if len(v) > 1}, dict(seen), {k: v for k, v in opens.items() if len(v) > 4}, dict(sizes)


def window(ms, size):
    """The last `size` different messages, or nothing when they are too few or look like a program's work."""
    out, had = [], set()
    for m in sorted(ms, key=lambda m: m[:2], reverse=True):
        # (at, turn, habits, same, letters, hour, country, state, start)
        if m[4] > 12 and m[3] in had:       # a click on "try again" sends the same words twice; short replies may repeat
            continue
        had.add(m[3])
        out.append(m)
        if len(out) == size:
            break
    if len(out) < size:
        return None
    if len({m[8] for m in out}) < size * .5 or sum(m[4] <= 300 for m in out) < size * .5:
        return None
    return out


def shown(ws):
    """The habits a window shows at least once."""
    b = 0
    for m in ws:
        b |= m[2]
        if m[2] & (BIT["please"] | BIT["thanks"]):
            b |= POLITE
        if m[5] < 5:
            b |= NIGHT
    return b


def table(windows, by=lambda w: "all", least=1):
    g = collections.defaultdict(list)
    for w in windows:
        g[by(w)].append(shown(w))
    return {str(k): {"people": len(v), **{n: sum(1 for b in v if b & BITS[n]) for n in ALL}} for k, v in sorted(g.items(), key=lambda x: -len(x[1])) if len(v) >= least}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--out", default="results")
    a.add_argument("--parts", default="0-85")
    a.add_argument("--workers", type=int, default=4)
    a.add_argument("--quiz", default="")
    o = a.parse_args()
    lo, hi = (int(x) for x in (o.parts.split("-") * 2)[:2])
    out = pathlib.Path(o.out)
    out.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path("files")
    tmp.mkdir(exist_ok=True)
    people, said, first, seen = collections.defaultdict(list), collections.defaultdict(set), collections.defaultdict(set), collections.Counter()
    opens, sizes = collections.defaultdict(set), collections.Counter()
    t0 = time.time()
    with multiprocessing.get_context("spawn").Pool(o.workers) as pool:
        for part, p, s, f, n, op, sz in pool.imap_unordered(one, [(k, str(tmp)) for k in range(lo, hi + 1)]):
            for k, v in p.items():
                people[k] = sorted(people[k] + v)[-60:]
            for k, v in s.items():
                said[k] |= v
            for k, v in f.items():
                first[k] |= v
            for k, v in op.items():
                opens[k] |= v
            sizes.update(sz)
            seen.update(n)
            print(part, n, "people so far", len(people), round(time.time() - t0), "s", flush=True)
    last = {}                                   # one window per person: the newest three months in which they wrote enough
    res = {"seen": dict(seen), "persons": len({k[0] for k in people}), "person_quarters": len(people)}
    for size in (20, 10, 5):
        last = {}
        for (who, q), ms in people.items():
            w = window(ms, size)
            if w and (who not in last or last[who][0] < q):
                last[who] = (q, w)
        ws = [w for _, w in last.values()]
        qs = {id(w): q for q, w in last.values()}
        res[f"window{size}"] = {
            "all": table(ws).get("all", {}),
            "year": table(ws, lambda w: qs[id(w)] // 10),
            "quarter": table(ws, lambda w: qs[id(w)]),
            "country": table(ws, lambda w: w[0][6] or "?", 60),
            "state": table([w for w in ws if w[0][6] == "United States"], lambda w: w[0][7] or "?", 60),
            "per message": {n: sum(1 for w in ws for m in w if m[2] & BITS[n]) for n in NAMES},
            "median letters": statistics.median(m[4] for w in ws for m in w) if ws else 0,
        }
        if size == 20:
            hours = collections.defaultdict(collections.Counter)
            for w in ws:
                for m in w:
                    hours[m[6]][m[5]] += 1
            res["hours"] = {c: dict(sorted(h.items())) for c, h in sorted(hours.items(), key=lambda x: -sum(x[1].values()))[:25]}
            res["how often"] = {n: dict(sorted(collections.Counter(sum(1 for m in w if m[2] & BIT[n]) for w in ws).items())) for n in NAMES}
            if o.quiz:
                q = o.quiz.split(",")
                clock = [w for w in ws if all(m[5] < 24 for m in w)]        # only people whose clock is known: one question is about the night
                c = collections.Counter(sum((1 << i) for i, n in enumerate(q) if shown(w) & BITS[n]) for w in clock)
                (out / "quiz.json").write_text(json.dumps({"habits": q, "people": len(clock), "share": {n: round(sum(1 for w in clock if shown(w) & BITS[n]) / len(clock), 4) for n in q}, "same": dict(sorted(c.items()))}))
    # what is typed most, counted in different people, and only what at least 100 of them typed
    res["replies"] = [[k, len(v)] for k, v in sorted(said.items(), key=lambda x: -len(x[1])) if len(v) >= 100]
    res["first messages"] = [[k, len(v)] for k, v in sorted(first.items(), key=lambda x: -len(x[1])) if len(v) >= 100]
    blind = collections.Counter((m[6], m[7]) for v in people.values() for m in v[-1:] if m[5] == 255)
    res["clock unknown"] = [[c, s, n] for (c, s), n in blind.most_common(80)]
    (out / "counts.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    res["openings"] = [[k, len(v)] for k, v in sorted(opens.items(), key=lambda x: -len(x[1])) if len(v) >= 300]
    res["openers"] = len({w for v in opens.values() for w in v})
    res["first message letters"] = dict(sorted(sizes.items()))
    n = res["window20"]["all"].get("people", 0)
    print(n, "people with 20 messages")
    for name in ALL:
        print(f"  {name:18s} {100 * res['window20']['all'].get(name, 0) / max(1, n):5.1f}%   of 10: {100 * res['window10']['all'].get(name, 0) / max(1, res['window10']['all'].get('people', 0)):5.1f}%")


if __name__ == "__main__":
    main()

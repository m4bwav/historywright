"""Words younger than the date: which words and pairs of an English text were (nearly) absent from print when it is said
to have been written, and common later. Rates per year come from the Google Books Ngram Viewer. Used by hw.py only."""

import re

import hw_net as N

API = "https://books.google.com/ngrams/json?"
FIRST, LAST, STEP = 1700, 2019, 5
RATIO = 0.02   # rate around the date against the later peak
FLOOR = 1e-8   # a later peak below this is too rare to mean anything
GAP = 50       # a word common within so many years was only ahead of print
PLAIN = {"the", "and", "of", "to", "in", "that", "with", "for", "my", "was", "it", "is"}  # an eighth of any English text and more
LONG_S = 1815  # until about here print used the long s, which the scans read as f: "poffeffion"


def grams(text):
    """Lower-case words of four letters and more, and pairs of words inside a phrase. A capitalised word is a name or opens a
    sentence, so it is left out."""
    out = []
    for part in re.split(r"[^A-Za-z' -]+|--+| - ", text.replace("\u2019", "'")):
        prev = None
        for w in part.split():
            w = w.strip("'-")
            ok = len(w) > 1 and re.fullmatch(r"[a-z][a-z'-]*", w)
            if ok:
                out += [w] if len(w) > 3 else []
                out += [prev + " " + w] if prev and max(len(w), len(prev)) > 3 else []
            prev = w if ok else None
    return list(dict.fromkeys(out))


def rates(words):
    """({word: rate per five years from 1700, or None when print never had it}, error). Twelve words a request."""
    got = {}
    for i in range(0, len(words), 12):
        part = words[i:i + 12]
        data, resp = N.get_json(API + N.qs({"content": ",".join(part), "year_start": FIRST, "year_end": LAST, "corpus": "en", "smoothing": 0}))
        if not isinstance(data, list):
            return got, resp.error or "no list of series"
        series = {re.sub(r" (?=['-])|(?<=-) ", "", str(x.get("ngram"))): x.get("timeseries") for x in data if isinstance(x, dict)}
        for w in part:
            t = series.get(w)
            got[w] = [sum(t[j:j + STEP]) / STEP for j in range(0, len(t) - STEP + 1, STEP)] if t else None
    return got, None


def judge(series, year):
    """(rate around the date / later peak, decade from which it was common), or None when the word is no younger than the date."""
    i = (year - FIRST) // STEP
    near, late = series[max(0, i - 5):i + 2], series[i + 2:]
    tops = [sum(late[j:j + 4]) / 4 for j in range(len(late) - 3)]
    if not tops or max(tops) < FLOOR or sum(near) / len(near) >= RATIO * max(tops):
        return None
    common = FIRST + STEP * (i + 2 + next(j for j, x in enumerate(late) if x >= max(tops) / 10))
    return (round(sum(near) / len(near) / max(tops), 4), common // 10 * 10) if common >= year + GAP else None


def younger(text, year, limit=400):
    """Every word and pair of the text that print hardly knew at the date and used a good deal later."""
    if not FIRST + 20 <= year <= LAST - 40:
        return {"ok": False, "error": "--year must be from %d to %d: earlier print is too thin, and a later date leaves no later years to compare"
                % (FIRST + 20, LAST - 40)}
    if limit < 1:
        return {"ok": False, "error": "--limit must be 1 or more"}
    words = grams(text)
    if not words:
        return {"ok": False, "error": "no English words in the text"}
    every = re.findall(r"[^\W\d_]+", text.lower())
    if len(every) >= 40 and sum(w in PLAIN for w in every) < len(every) / 20:
        return {"ok": False, "error": "this does not read as English, and only English is checked"}
    asked = words[:limit]
    got, err = rates(asked)
    hits = {w: judge(t, year) for w, t in got.items() if t}
    hits = {w: h for w, h in hits.items() if h}
    if year < LONG_S and not err:  # print it with the long s before blaming it
        old = {w: re.sub(r"s(?=[a-z])", "f", w) for w in hits}
        old = {w: f for w, f in old.items() if f != w}
        more, err = rates(sorted(set(old.values())))
        for w, f in old.items():
            if f not in more:
                hits.pop(w)  # not asked, so nothing is said about it
            elif more[f]:
                hits[w] = judge([a + b for a, b in zip(got[w], more[f])], year)
    rows = [{"text": w, "share_of_later_peak": h[0], "common_from": h[1]} for w, h in hits.items() if h]
    found = {r["text"]: r for r in rows if " " not in r["text"]}
    for r in [r for r in rows if " " in r["text"]]:  # a pair that holds a flagged word is the same find
        owner = next((found[w] for w in r["text"].split() if w in found), None)
        if owner:
            owner.setdefault("also_in", []).append(r["text"])
            rows.remove(r)
    rows.sort(key=lambda r: (r["share_of_later_peak"], -r["common_from"]))
    out = {"ok": not err, "year": year, "asked": len(got), "not_asked": len(words) - len(got), "younger": rows,
           "source": "Google Books Ngram Viewer, English"}
    if err:
        out["error"] = "stopped early: %s" % err
    return out

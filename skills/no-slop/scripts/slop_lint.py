#!/usr/bin/env python3
"""Flag mechanical AI-writing patterns in .md / .txt / .html files.

Usage:
    python3 slop_lint.py [--budget WORDS] FILE [FILE ...] [--json]

For HTML slide decks (<section class="slide">), it also reports words per
slide, excluding speaker notes (<aside class="notes">), <svg>, <code> and <pre>.

A clean result does not mean the writing is good. It means none of the
mechanical tells were found. Fix flags by rewriting around a concrete fact or
by deleting the sentence, never by swapping in a synonym.
"""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

VOCAB = [
    "leverage", "leverages", "leveraging", "leveraged", "unlock", "unlocks", "unlocking",
    "supercharge", "supercharges", "supercharged", "seamless", "seamlessly", "robust",
    "delve", "delves", "delving", "tapestry", "landscape", "realm", "journey",
    "navigate", "navigating", "empower", "empowers", "empowering", "elevate", "elevates",
    "streamline", "streamlines", "streamlined", "cutting-edge", "game-changer",
    "game-changing", "harness", "harnessing", "holistic", "synergy", "synergies",
    "paradigm", "transformative", "pivotal", "crucial", "vital", "testament", "foster",
    "fostering", "bustling", "revolutionize", "revolutionizes", "revolutionary",
    "effortless", "effortlessly", "unparalleled", "unleash", "unleashes", "embark",
    "meticulous", "meticulously", "intricate", "myriad", "plethora", "ever-evolving",
    "world-class", "best-in-class", "next-level", "powerful",
]
INTENSIFIERS = [
    "truly", "incredibly", "deeply", "extremely", "arguably", "essentially",
    "basically", "literally", "absolutely", "remarkably",
]
SIGNPOSTS = [
    r"here'?s the thing", r"let'?s dive in", r"let'?s dive into", r"dive deep",
    r"deep dive", r"here'?s why", r"here'?s how", r"it'?s worth noting",
    r"let'?s break (it|this) down", r"buckle up", r"without further ado",
    r"in this (post|article|guide), (we|i)'?ll", r"the short answer", r"spoiler",
    r"^\s*here'?s what\b", r"^\s*here'?s (a|the) (quick|short) ",
]
FRAMES = [
    r"in today'?s (fast-paced|digital|modern|ever-changing)", r"in the ever-",
    r"in conclusion", r"at the end of the day", r"^\s*ultimately,", r"in a world where",
    r"now more than ever", r"when it comes to", r"the future of \w+ is",
    r"isn'?t just a", r"more than just a",
]
CONTRAST = [
    r"\bnot (just|only|merely|simply) [^.;:!?]{1,60}?,? but( also)?\b",
    r"\b(it|this|that)(?:'|’)?s not (about )?[^.;:!?]{1,50}[,;.—–-]+\s*(it|this|that)(?:'|’)?s\b",
    r"\b(it|this|that) (is|was)n(?:'|’)?t (just |only )?(about )?[^.;:!?]{1,50}[.;—–-]+\s*(it|this|that)(?:'|’)?s\b",
    r"\bisn(?:'|’)?t (just |only )?about [^.]{1,60}\.\s+(it|this)(?:'|’)?s about\b",
    r"\bless [a-z]+, more [a-z]+\b",
]
REVEAL = [
    r"(?:^|[.!]\s+)(?:the|so the|and the) (result|answer|catch|kicker|twist|problem|truth|secret|bottom line|best part|upshot|outcome)\?",
    r"(?:^|\n)\s*(?:why|what) does (this|that|it) matter\?",
    r"(?:^|[.!]\s+)sound familiar\?",
]
_P = r"[A-Za-z'’-]+(?: [A-Za-z'’-]+){0,2}"
TRIPLET = re.compile(
    r"(?:^|(?<=[.!?:]\s)|(?<=\n))"
    rf"((?:{_P}), (?:{_P}), (?:and )?(?:{_P})[.!]|(?:{_P}), (?:{_P}),? and (?:{_P})[.!])",
    re.M,
)
STACCATO = re.compile(r"(?:^|(?<=\s))((?:[A-Z][a-z'’-]+(?: [a-z'’-]+)?\. ){2,}[A-Z][a-z'’-]+(?: [a-z'’-]+)?\.)", re.M)
BOLD_LEAD = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+\*\*[^*\n]{1,40}(?::\*\*|\*\*\s*[:—–-])", re.M)
EMOJI_LEAD = re.compile(r"^\s*(?:#+\s*|[-*+]\s+)?[\U0001F300-\U0001FAFF☀-➿]", re.M)
ANTITHESIS = re.compile(r"\b[a-z]+,\s+not\s+(?:a |an |the )?[a-z]+\b|\brather than\b", re.I)
EMDASH = re.compile(r"—|(?<=\w) -- (?=\w)|(?<=\w) – (?=\w)")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’-]*")


class DeckParser(HTMLParser):
    """Collect visible text, and per-slide on-slide words."""

    SKIP = {"script", "style"}
    NOT_ON_SLIDE = {"svg", "code", "pre", "aside"}
    BLOCK = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "section", "aside", "tr", "td", "th", "text", "tspan", "figcaption", "blockquote", "ul", "ol"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, bool, bool]] = []  # tag, skip, off-slide
        self.text: list[str] = []
        self.slides: list[dict] = []
        self.slide_depth: int | None = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        skip = tag in self.SKIP or (self.stack and self.stack[-1][1])
        off = tag in self.NOT_ON_SLIDE or "notes" in cls or (self.stack and self.stack[-1][2])
        if tag in {"br", "img", "hr", "meta", "link", "input"}:
            return
        self.stack.append((tag, bool(skip), bool(off)))
        if self.slide_depth is None and (("slide" in cls) or (tag == "section")):
            self.slide_depth = len(self.stack)
            title = a.get("data-title") or a.get("id") or ""
            self.slides.append({"index": len(self.slides) + 1, "id": title, "words": 0, "text": []})
        self.text.append("\n" if tag in self.BLOCK else " ")

    def handle_endtag(self, tag):
        self.text.append("\n" if tag in self.BLOCK else " ")
        # pop to the matching tag
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                if self.slide_depth is not None and i + 1 <= self.slide_depth:
                    self.slide_depth = None
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.stack and self.stack[-1][1]:
            return
        self.text.append(data)
        if self.slide_depth is not None and self.slides and not (self.stack and self.stack[-1][2]):
            words = WORD.findall(data)
            self.slides[-1]["words"] += len(words)
            if data.strip():
                self.slides[-1]["text"].append(data.strip())


class DocToMd(HTMLParser):
    """Render an HTML document page as rough Markdown so density() can measure it."""

    # figures (diagrams, steppers, charts and their captions) do not count against the body budget
    SKIP = {"script", "style", "svg", "head", "figure"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip = 0
        self.pre = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self.skip += 1
            return
        if self.skip:
            return
        if tag == "details" and "appendix" in (a.get("class") or "").split():
            self.out.append("\n\n## Appendix\n\n")
        elif tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.out.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "pre":
            self.pre += 1
            self.out.append("\n```\n")
        elif tag == "code" and not self.pre:
            self.out.append("`")
        elif tag in {"p", "div", "figure", "figcaption", "table", "ul", "ol", "blockquote", "section"}:
            self.out.append("\n\n")
        elif tag == "tr":
            self.out.append("\n| ")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag == "br":
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag == "pre":
            self.pre = max(0, self.pre - 1)
            self.out.append("\n```\n")
        elif tag == "code" and not self.pre:
            self.out.append("`")
        elif tag in {"td", "th"}:
            self.out.append(" | ")
        elif tag == "summary":
            self.out.append("\n\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data if self.pre else re.sub(r"\s+", " ", data))


def strip_markdown(src: str) -> str:
    src = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), src, flags=re.S)
    src = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), src, flags=re.S)
    src = re.sub(r"`[^`\n]*`", "CODE", src)
    src = re.sub(r"\]\([^)]*\)", "]", src)
    src = re.sub(r"^---\n.*?\n---\n", lambda m: "\n" * m.group(0).count("\n"), src, flags=re.S)
    return src


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def scan(text: str) -> dict:
    flags: list[dict] = []
    low = text.lower()

    def add(cat: str, m: re.Match, src: str) -> None:
        snippet = src[max(0, m.start() - 30): m.end() + 30].replace("\n", " ").strip()
        flags.append({"category": cat, "line": line_of(src, m.start()), "match": m.group(0).strip(), "context": snippet})

    for w in VOCAB:
        for m in re.finditer(rf"\b{re.escape(w)}\b", low):
            add("inflated-vocab", m, text)
    for p in SIGNPOSTS:
        for m in re.finditer(p, low, re.M):
            add("signposting", m, text)
    for p in FRAMES:
        for m in re.finditer(p, low, re.M):
            add("frame-opener-closer", m, text)
    for p in CONTRAST:
        for m in re.finditer(p, low, re.M):
            add("contrast-frame", m, text)
    for p in REVEAL:
        for m in re.finditer(p, low, re.M):
            add("reveal-question", m, text)
    for m in TRIPLET.finditer(text):
        # ignore lines that are clearly lists of names / labels in tables
        if "|" in text[text.rfind("\n", 0, m.start()) + 1: m.end()]:
            continue
        add("fragment-triplet", m, text)
    for m in STACCATO.finditer(text):
        add("staccato-fragments", m, text)
    for m in BOLD_LEAD.finditer(text):
        add("bold-lead-bullet", m, text)
    for m in EMOJI_LEAD.finditer(text):
        add("emoji-structure", m, text)

    intens = []
    for w in INTENSIFIERS:
        for m in re.finditer(rf"\b{re.escape(w)}\b", low):
            intens.append({"category": "intensifier", "line": line_of(text, m.start()), "match": m.group(0)})

    words = len(WORD.findall(text))
    dashes = len(EMDASH.findall(text))
    bold = sum(1 for f in flags if f["category"] == "bold-lead-bullet")
    # a few bold-lead bullets are fine; only count the habit
    if bold < 4:
        flags = [f for f in flags if f["category"] != "bold-lead-bullet"]
    dash_limit = max(1, words // 150)
    if dashes > dash_limit:
        flags.append({"category": "em-dash-habit", "line": 0, "match": f"{dashes} em dashes in {words} words (limit {dash_limit})", "context": ""})

    anti = list(ANTITHESIS.finditer(text))
    anti_limit = max(1, words // 120)
    if len(anti) > anti_limit:
        ex = "; ".join(text[max(0, m.start() - 25): m.end() + 10].replace("\n", " ").strip() for m in anti[:4])
        flags.append({"category": "antithesis-habit", "line": 0, "match": f"{len(anti)} 'X, not Y' / 'rather than' in {words} words (limit {anti_limit})", "context": ex})

    per100 = round(100 * len(flags) / words, 2) if words else 0.0
    return {
        "words": words,
        "flags": flags,
        "flag_count": len(flags),
        "flags_per_100_words": per100,
        "intensifiers": intens,
        "em_dashes": dashes,
    }


APPENDIX_HEAD = re.compile(r"^#{1,6}\s*(appendix|reference|sources)\b", re.I | re.M)
BRACKET = re.compile(r"\[(?:proposed|verify|add|your|tbd|todo)\b[^\]]*\]", re.I)


def density(raw: str, budget: int | None) -> tuple[list[dict], dict]:
    """Checks that phrase-level linting misses: too much, too dense."""
    m = APPENDIX_HEAD.search(raw)
    body_raw = raw[: m.start()] if m else raw
    body_raw = re.sub(r"<!--.*?-->", "", body_raw, flags=re.S)
    no_fences = re.sub(r"```.*?```", "", body_raw, flags=re.S)
    prose_lines = [l for l in no_fences.splitlines() if l.strip() and not l.lstrip().startswith(("|", "#", "```"))]
    prose = "\n".join(prose_lines)
    body_words = len(WORD.findall(strip_markdown(body_raw)))
    codes = len(re.findall(r"`[^`\n]+`", prose))
    brackets = BRACKET.findall(no_fences)
    sents = [x for x in re.split(r"(?<=[.!?])\s+", re.sub(r"`[^`\n]+`", "X", prose)) if len(x.split()) > 2]
    long_s = [x for x in sents if len(x.split()) > 25]
    paras = [b for b in re.split(r"\n\s*\n", no_fences) if b.strip() and not b.lstrip().startswith(("|", "#", "-", "*", "1."))]
    long_p = [b for b in paras if len([x for x in re.split(r"(?<=[.!?])\s+", b) if len(x.split()) > 2]) > 3]
    stats = {"body_words": body_words, "appendix": bool(m), "code_spans_per_100": round(100 * codes / body_words, 1) if body_words else 0.0,
             "bracket_markers": len(brackets), "long_sentence_share": round(len(long_s) / len(sents), 2) if sents else 0.0,
             "long_paragraphs": len(long_p)}
    flags = []
    def add(cat, msg):
        flags.append({"category": cat, "line": 0, "match": msg, "context": ""})
    if budget and body_words > budget * 1.1:
        add("over-budget", f"body is {body_words} words against a budget of {budget}: cut, or move detail to an appendix")
    if body_words >= 150 and codes / body_words > 0.015:
        add("code-confetti", f"{codes} inline code spans in {body_words} body words: keep code for what readers type; paths go in Sources")
    if len(brackets) > 3:
        add("bracket-markers", f"{len(brackets)} bracket markers ({', '.join(brackets[:3])}...): use a To agree table or the handover")
    if len(sents) >= 8 and len(long_s) / len(sents) > 0.15:
        add("long-sentences", f"{len(long_s)} of {len(sents)} sentences run over 25 words")
    if len(long_p) > 2:
        add("long-paragraphs", f"{len(long_p)} paragraphs run over 3 sentences")
    return flags, stats


def lint_file(path: Path, budget: int | None = None) -> dict:
    raw = path.read_text(encoding="utf-8", errors="replace")
    result: dict = {"file": str(path)}
    if path.suffix.lower() in {".html", ".htm"}:
        p = DeckParser()
        p.feed(raw)
        text = re.sub(r"[ \t]+", " ", "".join(p.text))
        text = re.sub(r"\n\s*\n+", "\n", text)
        result.update(scan(text))
        if not p.slides:
            d = DocToMd()
            d.feed(raw)
            md = "".join(d.out)
            dflags, stats = density(md, budget)
            result["flags"].extend(dflags)
            result["flag_count"] = len(result["flags"])
            result["flags_per_100_words"] = round(100 * result["flag_count"] / result["words"], 2) if result["words"] else 0.0
            result["density"] = stats
        if p.slides:
            slides = [{"index": s["index"], "id": s["id"], "words": s["words"], "preview": " / ".join(s["text"])[:90]} for s in p.slides]
            counts = [s["words"] for s in slides]
            result["slides"] = {
                "count": len(slides),
                "mean_words": round(sum(counts) / len(counts), 1),
                "max_words": max(counts),
                "over_budget": [s for s in slides if s["words"] > 12],
                "all": slides,
            }
    else:
        result.update(scan(strip_markdown(raw)))
        dflags, stats = density(raw, budget)
        result["flags"].extend(dflags)
        result["flag_count"] = len(result["flags"])
        result["flags_per_100_words"] = round(100 * result["flag_count"] / result["words"], 2) if result["words"] else 0.0
        result["density"] = stats
    return result


def print_human(r: dict) -> None:
    print(f"== {r['file']}")
    print(f"   words: {r['words']}   flags: {r['flag_count']} ({r['flags_per_100_words']}/100 words)   em dashes: {r['em_dashes']}   intensifiers: {len(r['intensifiers'])}")
    for f in r["flags"]:
        loc = f"L{f['line']}" if f["line"] else "   "
        ctx = f"   ...{f['context']}..." if f.get("context") else ""
        print(f"   [{f['category']}] {loc}: {f['match']!r}{ctx}")
    if r["intensifiers"]:
        print("   intensifiers (cut or replace with a number): " + ", ".join(f"L{i['line']} {i['match']}" for i in r["intensifiers"]))
    d = r.get("density")
    if d:
        print(f"   body: {d['body_words']} words{' (+ appendix)' if d['appendix'] else ''}   code spans/100w: {d['code_spans_per_100']}   bracket markers: {d['bracket_markers']}   long sentences: {int(100 * d['long_sentence_share'])}%   long paragraphs: {d['long_paragraphs']}")
    s = r.get("slides")
    if s:
        print(f"   slides: {s['count']}   mean words/slide: {s['mean_words']}   max: {s['max_words']}   over 12 words: {len(s['over_budget'])}")
        for o in s["over_budget"]:
            print(f"     slide {o['index']} {o['id']}: {o['words']} words  \"{o['preview']}\"")
    if not r["flags"]:
        print("   no mechanical tells found (now reread it as the reader who knows the author)")


def main(argv: list[str]) -> int:
    as_json = "--json" in argv
    budget = None
    if "--budget" in argv:
        i = argv.index("--budget"); budget = int(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    files = [Path(a) for a in argv if a != "--json"]
    if not files:
        print(__doc__)
        return 2
    results = [lint_file(f, budget) for f in files]
    if as_json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print_human(r)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

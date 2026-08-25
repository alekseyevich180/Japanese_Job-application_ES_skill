#!/usr/bin/env python3
"""Lightweight, dependency-free review helper for Japanese Entry Sheets.

Findings identify passages for human/AI review. They are not automatic errors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


PATTERNS = [
    ("generic_enthusiasm", r"(?:深く|強く|非常に)共感(?:し|して)|非常に魅力を感じ"),
    ("empty_learning", r"多くのことを学(?:び|ん)|貴重な経験(?:に|と)な"),
    ("inflated_claim", r"(?:大きく|必ず)貢献できる|貢献できると確信"),
    ("translationese_can", r"することができ(?:る|ました|ます)"),
    ("translationese_viewpoint", r"という(?:点|観点)(?:で|から)"),
    ("translationese_by", r"することによって"),
    ("translationese_have", r"(?:能力|経験|知識|強み|スキル)を持ってい(?:る|ます)"),
    ("contrast_mold", r"(?:単に|ただ)\S{0,18}ではなく|だけでなく"),
    ("vague_effort", r"(?:一生懸命|全力で)頑張(?:り|った|りました)"),
    ("vague_business", r"価値創出|シナジー|成長環境|グローバルな舞台"),
]

SEMICONDUCTOR_PATTERNS = [
    ("semiconductor_chinese_term", r"良率|制程|光刻|刻蚀|晶圆|调控|落地"),
    ("semiconductor_generic_fit", r"半導体業界(?:の発展)?に貢献|最先端(?:の)?技術に魅力|高い技術力に魅力"),
    ("semiconductor_vague_ai", r"AI(?:を|で)活用して(?:製造|開発|半導体)(?:を)?(?:革新|変革)"),
]

SENTENCE_SPLIT = re.compile(r"(?<=[。！？!?])|\n+")
LEADING_MARKUP = re.compile(r"^\s*(?:[-*+]\s+|#{1,6}\s+|\d+[.)]\s+)?")
JAPANESE = re.compile(r"[ぁ-んァ-ヶ一-龠]")


def visible_text(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    return text


def sentences(text: str) -> list[str]:
    result = []
    for part in SENTENCE_SPLIT.split(visible_text(text)):
        sentence = LEADING_MARKUP.sub("", part).strip()
        if sentence and JAPANESE.search(sentence):
            result.append(sentence)
    return result


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def lint(text: str, *, semiconductor: bool = False) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    clean = visible_text(text)

    for category, pattern in PATTERNS:
        for match in re.finditer(pattern, clean):
            findings.append(
                {
                    "category": category,
                    "line": line_number(clean, match.start()),
                    "text": match.group(0),
                    "message": "文脈上、具体的な行動・理由・対象に置き換えられるか確認してください。",
                }
            )

    if semiconductor:
        for category, pattern in SEMICONDUCTOR_PATTERNS:
            for match in re.finditer(pattern, clean):
                findings.append(
                    {
                        "category": category,
                        "line": line_number(clean, match.start()),
                        "text": match.group(0),
                        "message": "半導体分野の自然な日本語または具体的な工程・製品・課題に置き換えられるか確認してください。",
                    }
                )

    sents = sentences(clean)
    for index, sentence in enumerate(sents, start=1):
        compact = re.sub(r"\s+", "", sentence)
        if len(compact) >= 85:
            findings.append(
                {
                    "category": "long_sentence",
                    "sentence": index,
                    "length": len(compact),
                    "text": compact[:60] + ("…" if len(compact) > 60 else ""),
                    "message": "主述関係や修飾範囲を一読で追えるか確認してください。",
                }
            )
        if compact.startswith("私は"):
            findings.append(
                {
                    "category": "first_person_opening",
                    "sentence": index,
                    "text": compact[:40],
                    "message": "主語が必要か確認してください。単発なら問題ありません。",
                }
            )

    openings = []
    endings = []
    for sentence in sents:
        compact = re.sub(r"\s+", "", sentence)
        opening = re.sub(r"^[「『（(]", "", compact)[:4]
        ending_match = re.search(r"([ぁ-んァ-ヶ一-龠]{1,8}(?:です|ます|ました|ません|たいです|と考えています))[。！？!?]?$", compact)
        if opening:
            openings.append(opening)
        if ending_match:
            endings.append(ending_match.group(1))

    for opening, count in Counter(openings).items():
        if count >= 3:
            findings.append(
                {
                    "category": "repeated_opening",
                    "text": opening,
                    "count": count,
                    "message": "同じ書き出しが続いて不自然でないか確認してください。",
                }
            )
    for ending, count in Counter(endings).items():
        if count >= 3:
            findings.append(
                {
                    "category": "repeated_ending",
                    "text": ending,
                    "count": count,
                    "message": "内容上自然な反復か、文型が単調になっていないか確認してください。",
                }
            )

    first_person_count = sum(1 for s in sents if re.sub(r"\s+", "", s).startswith("私は"))
    if len(sents) >= 4 and first_person_count / len(sents) >= 0.5:
        findings.append(
            {
                "category": "first_person_overuse",
                "count": first_person_count,
                "sentences": len(sents),
                "message": "文頭の「私は」が多いため、省略しても主語が明確か確認してください。",
            }
        )
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Japanese ES naturalness review helper")
    parser.add_argument("file", type=Path, help="UTF-8 text or Markdown draft")
    parser.add_argument("--json", action="store_true", help="output JSON")
    parser.add_argument("--limit", type=int, help="target character limit")
    parser.add_argument(
        "--semiconductor",
        action="store_true",
        help="enable semiconductor terminology and generic-fit review",
    )
    args = parser.parse_args()

    try:
        text = args.file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    raw_count = len(text.replace("\r", "").replace("\n", ""))
    no_whitespace_count = len(re.sub(r"\s+", "", text))
    result = {
        "file": str(args.file),
        "counts": {
            "raw_excluding_newlines": raw_count,
            "excluding_all_whitespace": no_whitespace_count,
            "limit": args.limit,
            "within_limit_raw": None if args.limit is None else raw_count <= args.limit,
            "within_limit_no_whitespace": None if args.limit is None else no_whitespace_count <= args.limit,
        },
        "findings": lint(text, semiconductor=args.semiconductor),
        "note": "Findings are review prompts, not automatic errors.",
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        counts = result["counts"]
        print(f"characters (excluding newlines): {counts['raw_excluding_newlines']}")
        print(f"characters (excluding whitespace): {counts['excluding_all_whitespace']}")
        if args.limit is not None:
            print(f"limit: {args.limit}")
        findings = result["findings"]
        print(f"findings: {len(findings)}")
        for finding in findings:
            location = finding.get("line") or finding.get("sentence") or "-"
            print(f"- [{finding['category']}] {location}: {finding['message']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

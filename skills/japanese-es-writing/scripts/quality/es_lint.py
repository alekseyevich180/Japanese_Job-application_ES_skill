#!/usr/bin/env python3
"""Lightweight, dependency-free review helper for Japanese Entry Sheets.

Findings identify passages for human/AI review. They are not automatic errors.
The rule-based categories follow references/es/revision-rules.md.

A file may hold one draft or a whole company's working notes. Each blank-line-separated
Japanese paragraph is treated as one answer; prompt headers and Chinese notes are skipped.
Pass --single-answer to treat the whole file as one answer.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


DEFAULT_MESSAGE = "文脈上、具体的な行動・理由・対象に置き換えられるか確認してください。"

PATTERNS = [
    ("generic_enthusiasm", r"(?:深く|強く|非常に)共感(?:し|して)|非常に魅力を感じ"),
    ("empty_learning", r"多くのことを学(?:び|ん)|貴重な経験(?:に|と)な"),
    ("inflated_claim", r"(?:大きく|必ず)貢献できる|貢献できると確信"),
    ("translationese_can", r"ことができ(?:る|ました|ます)|ことが可能(?:です|になり|になる|とな)"),
    ("translationese_viewpoint", r"という(?:点|観点)(?:で|から)"),
    ("translationese_by", r"することによって"),
    ("translationese_have", r"(?:能力|経験|知識|強み|スキル)を持ってい(?:る|ます)"),
    ("contrast_mold", r"(?:単に|ただ)\S{0,18}ではなく|だけでなく"),
    ("vague_effort", r"(?:一生懸命|全力で)頑張(?:り|った|りました)"),
    ("vague_business", r"価値創出|シナジー|成長環境|グローバルな舞台"),
]

# 「て、」 that is part of a compound particle or connective (において、として、そして、…)
# does not count as a te-form chain.
TE_COMMA = (
    r"(?<!おい)(?<!つい)(?<!対し)(?<!関し)(?<!とし)(?<!よっ)(?<!とっ)"
    r"(?<!通じ)(?<!応じ)(?<!加え)(?<!向け)(?<!かけ)(?<!そし)て、"
)

RULE_PATTERNS = [
    (
        "particle_ni",
        r"へ(?:つな|繋)げ|へ(?:活|生)か",
        "「〜につなげる」「〜に活かす」にできるか確認してください。",
    ),
    (
        "overclaim",
        r"確立し|独創性を発揮|誰でも再現",
        "事実に合わせて「見直した」「工夫した」「同じ条件から再生成できる」などにできるか確認してください。",
    ),
    (
        "tense_check",
        r"ようにしています|と感じています|ことが多くあります",
        "終わった経験なら過去形（〜ようにしました、〜と感じました、〜ことがありました）にします。今も続く研究や習慣なら残してください。",
    ),
    (
        "indirect_question",
        r"なぜ[^。]{1,40}?のかを",
        "「〜理由を」「〜要因を」など名詞にできるか確認してください。",
    ),
    (
        "te_chain",
        TE_COMMA + r"[^。]{0,40}?" + TE_COMMA,
        "「〜て、〜て、」が続いています。「〜し、」「〜を用い、」などの連用中止形にできるか確認してください。",
    ),
    (
        "chinese_collocation",
        r"計算コストが(?:大きい|高い)|落地|调控|良率",
        "中国語由来の言い方です。「計算時間がかかる」など日本語の表現に置き換えてください。",
    ),
    (
        "ai_vocabulary",
        r"不可欠|多角的|非常に重要|極めて重要|包括的|総合的|核心的|培(?:う|い|っ|わ|え|お)|言語化(?:し|する)|深掘り(?:し|する)|正面から(?:扱|見|書|向)|していきたいと思います",
        "AIらしい言い回しや空虚な動詞です。具体的な行動や対象に置き換えられるか確認してください。",
    ),
    (
        "filler_word",
        r"自ら|これまで、|特に|強く|また、",
        "なくても意味が通るなら削除します。「自ら」は自分と他者の行動を区別する場合だけ残してください。",
    ),
    (
        "register_check",
        r"見分け|見つけ|(?<!ま)での",
        "書き言葉（識別する、見いだす、における）が自然か確認してください。漢語を重ねすぎないようにします。",
    ),
    (
        "comma_after_short_subject",
        r"私は、",
        "短い主語の後の読点は省けます。長い文で係り受けを示すために必要なら残してください。",
    ),
    (
        "generic_company_praise",
        r"技術力が高|高い技術力|業界をリード|最先端(?:の)?技術|貴社の発展",
        "どの企業にも当てはまる表現です。具体的な事業部・中期経営計画の重点領域・製品・工程に置き換えてください。",
    ),
    (
        "vague_transfer",
        r"研究経験を(?:活|生)かし|研究で(?:学んだ|得た|培った)(?:こと|経験|力)を(?:活|生)かし",
        "企業側の粒度（具体的な工程・業務）に合わせ、自分の経験がどの場面で役立つかを1文で具体的に示してください。",
    ),
    (
        "review_site_citation",
        r"OpenWork|オープンワーク|口コミ|クチコミ|就活会議|ワンキャリア|ONE\s*CAREER",
        "口コミサイトや就活サイトはES内の出典として書かず、未確認の内部情報も入れないでください。",
    ),
    (
        "inanimate_metaphor",
        r"浮き彫りに(?:し|され)|可能にし(?:た|まし|て|ます)|もたらし(?:た|まし|て|ます)|示唆してい(?:る|ます)",
        "無生物主語や翻訳調になりやすい表現です。誰が何をして何が起きたかを具体的な動詞で書いてください。",
    ),
    (
        "ai_hedging_closer",
        r"と言えるでしょう|と言えます|ではないでしょうか|ではないかと思います|ということ(?:です|になります)",
        "AI生成文や解説記事に多い結びです。ESでは自身の判断や行動に基づく自然な言い切りに整えてください。",
    ),
    (
        "stiff_translationese",
        r"に他なら(?:ない|ず|ません)|であることは間違い(?:ない|ありません)|と認識しています",
        "硬すぎる翻訳調やAI定型表現です。「〜と聞きました」「〜が課題です」など自然な口調にできるか確認してください。",
    ),
]

SEMICONDUCTOR_PATTERNS = [
    ("semiconductor_chinese_term", r"制程|光刻|刻蚀|晶圆"),
    ("semiconductor_generic_fit", r"半導体業界(?:の発展)?に貢献"),
    ("semiconductor_vague_ai", r"AI(?:を|で)活用して(?:製造|開発|半導体)(?:を)?(?:革新|変革)"),
]
SEMICONDUCTOR_MESSAGE = "半導体分野の自然な日本語または具体的な工程・製品・課題に置き換えられるか確認してください。"

# Abbreviations that may stay without a full name (common instruments, processes,
# software and business terms). Extend per run with --allow.
ALLOWED_ABBREVIATIONS = {
    # instruments and analysis
    "SEM", "TEM", "STEM", "XRD", "XPS", "XRF", "AFM", "STM", "EDS", "EDX",
    "FT", "IR", "GC", "MS", "NMR", "UV", "QCM", "ICP",
    # processes
    "ALD", "CVD", "PVD", "MBE", "CMP", "RIE",
    # software and computing
    "LAMMPS", "VASP", "CP2K", "COMSOL", "MATLAB", "CUDA",
    "AI", "IT", "DX", "IoT", "LLM", "GPU", "CPU", "OS", "PC", "API", "UI", "UX",
    "CAD", "CAE", "EDA", "TCAD", "URL", "PDF", "SNS",
    # devices and business
    "SSD", "LED", "LSI", "CMOS", "MEMS", "EV",
    "ES", "PR", "OB", "OG", "MR", "OJT", "PoC", "KPI", "TOEIC", "JLPT", "No",
}

ABBREVIATION_TOKEN = re.compile(r"(?<![A-Za-z0-9])((?:[A-Z][a-z]?\d*){1,6})(?![A-Za-z0-9])")
ABBREVIATION_MESSAGE = (
    "材料名、元素記号、反応名の略称は初出で「二酸化ケイ素（SiO2）」のように全称を書きます。"
    "社名、製品名、ソフト名、雑誌名なら問題ありません（--allow で除外できます）。"
)

NAKAGURO = re.compile(r"[・･]")
KATAKANA = re.compile(r"[ァ-ヶー]")
NAKAGURO_MESSAGE = (
    "列挙は「、」で区切り、一部だけ挙げるなら「や」を使います。"
    "社名や職種名に元からある「・」なら残してください。"
)

CONNECTIVES = ("そこで", "その結果", "この経験から", "この経験を通じ", "結果として", "そのため", "また")

SENTENCE_SPLIT = re.compile(r"(?<=[。！？!?])|\n+")
BLOCK_SPLIT = re.compile(r"\n[ \t]*\n")
LEADING_MARKUP = re.compile(r"^\s*(?:[-*+]\s+|#{1,6}\s+|\d+[.)]\s+)?")
JAPANESE = re.compile(r"[ぁ-んァ-ヶ一-龠]")
HIRAGANA = re.compile(r"[ぁ-ん]")
CJK_OR_KANA = re.compile(r"[ぁ-んァ-ヶ一-鿿]")
# Prompt headers, tables, quotes and note labels in working files.
HEADER_LINE = re.compile(r"^\s*(?:\d+[.)．]|Q\d|[#■|>]|\*\*|回答案|[（(]备注)")
# Simplified-Chinese-only characters: a block with several of them is a Chinese note.
SIMPLIFIED_ONLY = re.compile(
    r"[这们说为种题时对发实现应该么还让给从过问产质检动开关话语计设认识习练间页处览复杂简单"
    r"际样结构统务论级维优选项确报东车电气术业专门]"
)


def visible_text(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    return text


def sentences(text: str) -> list[str]:
    result = []
    for part in SENTENCE_SPLIT.split(text):
        sentence = LEADING_MARKUP.sub("", part).strip()
        if sentence and JAPANESE.search(sentence):
            result.append(sentence)
    return result


def compact(sentence: str) -> str:
    return re.sub(r"\s+", "", sentence)


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def looks_like_answer(block: str) -> bool:
    """A Japanese prose paragraph, not a prompt line, header or Chinese note."""
    stripped = block.strip()
    if not stripped or HEADER_LINE.match(stripped):
        return False
    if len(SIMPLIFIED_ONLY.findall(stripped)) >= 3:
        return False
    hiragana = len(HIRAGANA.findall(stripped))
    letters = len(CJK_OR_KANA.findall(stripped))
    if hiragana < 20 or "。" not in stripped or letters == 0:
        return False
    if hiragana / letters < 0.2:
        return False
    return len(sentences(stripped)) >= 2 or len(compact(stripped)) >= 80


def answer_units(clean: str, *, single: bool) -> list[tuple[int, str]]:
    """Return (first line number, text) for each answer in the file."""
    if single:
        return [(1, clean)]
    parts = []
    position = 0
    for match in BLOCK_SPLIT.finditer(clean):
        parts.append((position, clean[position : match.start()]))
        position = match.end()
    parts.append((position, clean[position:]))
    return [(line_number(clean, start), block) for start, block in parts if looks_like_answer(block)]


def pattern_findings(block: str, first_line: int, patterns, message: str = DEFAULT_MESSAGE) -> list[dict[str, object]]:
    findings = []
    for entry in patterns:
        category, pattern = entry[0], entry[1]
        text_message = entry[2] if len(entry) > 2 else message
        for match in re.finditer(pattern, block):
            findings.append(
                {
                    "category": category,
                    "line": first_line + block.count("\n", 0, match.start()),
                    "text": match.group(0),
                    "message": text_message,
                }
            )
    return findings


def nakaguro_findings(block: str, first_line: int) -> list[dict[str, object]]:
    """Flag 「・」 used as a list separator; skip foreign names (ファン・デル) and numbers."""
    findings = []
    last_flagged = -100
    for match in NAKAGURO.finditer(block):
        index = match.start()
        before = block[index - 1] if index > 0 else ""
        after = block[index + 1] if index + 1 < len(block) else ""
        if not before or not after or before.isspace() or after.isspace():
            continue  # bullet or stray mark
        if KATAKANA.match(before) and KATAKANA.match(after):
            continue  # foreign name such as ファン・デル・ワールス
        if before.isdigit() and after.isdigit():
            continue
        if index - last_flagged <= 12:
            continue  # same list as the previous finding (A・B・C)
        last_flagged = index
        findings.append(
            {
                "category": "nakaguro_list",
                "line": first_line + block.count("\n", 0, index),
                "text": block[max(0, index - 8) : index + 9].replace("\n", " "),
                "message": NAKAGURO_MESSAGE,
            }
        )
    return findings


def abbreviation_findings(block: str, first_line: int, allowed: set[str], seen: set[str]) -> list[dict[str, object]]:
    """Flag the first use of a material, element or reaction abbreviation without its full name."""
    findings = []
    for match in ABBREVIATION_TOKEN.finditer(block):
        token = match.group(1)
        if token in seen:
            continue
        seen.add(token)
        if len(re.sub(r"\d", "", token)) < 2 or token in allowed:
            continue
        before = block[match.start() - 1] if match.start() > 0 else ""
        after = block[match.end() : match.end() + 12]
        if before in ("（", "("):
            continue  # written as 全称（略称）
        if after[:1] in ("（", "(") and JAPANESE.search(after):
            continue  # written as 略称（全称）
        findings.append(
            {
                "category": "abbreviation_first_use",
                "line": first_line + block.count("\n", 0, match.start()),
                "text": token,
                "message": ABBREVIATION_MESSAGE,
            }
        )
    return findings


def per_answer_findings(units: list[tuple[int, str]]) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    closing_keys: dict[str, list[int]] = defaultdict(list)
    closing_openings: dict[str, list[int]] = defaultdict(list)
    connective_answers: dict[str, set[int]] = defaultdict(set)

    for number, (line, block) in enumerate(units, start=1):
        sents = sentences(block)
        if not sents:
            continue
        compacts = [compact(s) for s in sents]

        first_person = block.count("私は")
        if first_person >= 2:
            findings.append(
                {
                    "category": "first_person_count",
                    "answer": number,
                    "line": line,
                    "count": first_person,
                    "message": "「私は」は1題につき1回まで、最初の文に置きます。",
                }
            )
        if first_person >= 1 and "私は" not in compacts[0]:
            findings.append(
                {
                    "category": "first_person_position",
                    "answer": number,
                    "line": line,
                    "message": "「私は」は最初の文に置きます。後の文では省いても主語が分かるか確認してください。",
                }
            )

        can_count = len(re.findall(r"ことができ(?:る|ました|ます)", block))
        if can_count >= 2:
            findings.append(
                {
                    "category": "can_overuse",
                    "answer": number,
                    "line": line,
                    "count": can_count,
                    "message": "「〜することができました」は1題につき1回まで、苦労して得た結果だけに使います。",
                }
            )

        contrast_count = len(re.findall(r"だけでなく|ではなく", block))
        if contrast_count >= 2:
            findings.append(
                {
                    "category": "contrast_overuse",
                    "answer": number,
                    "line": line,
                    "count": contrast_count,
                    "message": "「AだけでなくB」「AではなくB」は1題につき1回までにします。",
                }
            )

        for index in range(1, len(compacts)):
            previous, current = compacts[index - 1][:3], compacts[index][:3]
            if len(current) == 3 and previous == current:
                findings.append(
                    {
                        "category": "consecutive_opening",
                        "answer": number,
                        "line": line,
                        "text": current,
                        "message": "隣り合う文が同じ語で始まっています。",
                    }
                )

        for sentence in compacts:
            for connective in CONNECTIVES:
                if sentence.startswith(connective):
                    connective_answers[connective].add(number)
                    break

        last = compacts[-1].rstrip("。！？!?")
        if len(last) >= 6:
            closing_keys[last[-6:]].append(number)
        if len(sents) >= 2:
            closing_openings[compacts[-1][:5]].append(number)

    if len(units) >= 2:
        for key, answers in closing_keys.items():
            if len(answers) >= 2:
                findings.append(
                    {
                        "category": "repeated_closing",
                        "text": key,
                        "answers": answers,
                        "message": "同じ結びの動詞で終わる設問があります。学びました／身につけました／生かしたいです／確かめたいです などを使い分けてください。",
                    }
                )
        for opening, answers in closing_openings.items():
            if len(answers) >= 2:
                findings.append(
                    {
                        "category": "repeated_closing_opening",
                        "text": opening,
                        "answers": answers,
                        "message": "複数の設問の最後の文が同じ書き出しです。",
                    }
                )
        for connective, answers in connective_answers.items():
            if len(answers) >= 3:
                findings.append(
                    {
                        "category": "repeated_connective",
                        "text": connective,
                        "answers": sorted(answers),
                        "message": "同じ接続語で始まる文が多くの設問にあります。",
                    }
                )
    return findings


def lint(
    text: str,
    *,
    semiconductor: bool = False,
    single_answer: bool = False,
    allow: set[str] | None = None,
) -> list[dict[str, object]]:
    clean = visible_text(text)
    units = answer_units(clean, single=single_answer)
    # Text checks run on the answers only, so prompts and Chinese notes do not add noise.
    # A file without any recognizable answer paragraph is checked as a whole.
    scope = units or [(1, clean)]
    allowed = ALLOWED_ABBREVIATIONS | (allow or set())

    findings: list[dict[str, object]] = []
    seen_abbreviations: set[str] = set()
    for first_line, block in scope:
        findings += pattern_findings(block, first_line, PATTERNS)
        findings += pattern_findings(block, first_line, RULE_PATTERNS)
        findings += nakaguro_findings(block, first_line)
        findings += abbreviation_findings(block, first_line, allowed, seen_abbreviations)
        if semiconductor:
            findings += pattern_findings(block, first_line, SEMICONDUCTOR_PATTERNS, SEMICONDUCTOR_MESSAGE)

    sents = [sentence for _, block in scope for sentence in sentences(block)]
    for index, sentence in enumerate(sents, start=1):
        text_compact = compact(sentence)
        if len(text_compact) >= 85:
            findings.append(
                {
                    "category": "long_sentence",
                    "sentence": index,
                    "length": len(text_compact),
                    "text": text_compact[:60] + ("…" if len(text_compact) > 60 else ""),
                    "message": "85字以上の文です。「、」のところで二文に分けられるか確認してください。",
                }
            )

    openings = []
    endings = []
    for sentence in sents:
        text_compact = compact(sentence)
        opening = re.sub(r"^[「『（(]", "", text_compact)[:4]
        ending_match = re.search(
            r"([ぁ-んァ-ヶ一-龠]{1,8}(?:です|ます|ました|ません|たいです|と考えています))[。！？!?]?$",
            text_compact,
        )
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

    findings += per_answer_findings(scope)
    return findings


def answer_counts(units: list[tuple[int, str]], limit: int | None = None) -> list[dict[str, object]]:
    """Return per-answer character counts so multi-question ES files can be checked cleanly."""
    rows: list[dict[str, object]] = []
    for index, (first_line, block) in enumerate(units, start=1):
        stripped = block.strip()
        raw = len(stripped.replace("\r", "").replace("\n", ""))
        no_ws = len(re.sub(r"\s+", "", stripped))
        rows.append(
            {
                "answer": index,
                "line": first_line,
                "raw_excluding_newlines": raw,
                "excluding_all_whitespace": no_ws,
                "within_limit_raw": None if limit is None else raw <= limit,
                "within_limit_no_whitespace": None if limit is None else no_ws <= limit,
            }
        )
    return rows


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
    parser.add_argument(
        "--single-answer",
        action="store_true",
        help="treat the whole file as one answer (default: each Japanese paragraph is one answer)",
    )
    parser.add_argument(
        "--allow",
        default="",
        help="comma-separated names (company, product, software) to skip in abbreviation_first_use",
    )
    args = parser.parse_args()

    try:
        text = args.file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    allow = {item.strip() for item in args.allow.split(",") if item.strip()}
    clean = visible_text(text)
    units = answer_units(clean, single=args.single_answer) or [(1, clean)]
    per_answer = answer_counts(units, limit=args.limit)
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
        "answers": per_answer,
        "findings": lint(
            text,
            semiconductor=args.semiconductor,
            single_answer=args.single_answer,
            allow=allow,
        ),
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
        if len(per_answer) >= 2:
            print("per-answer counts:")
            for row in per_answer:
                status = ""
                if args.limit is not None:
                    status = " [OK]" if row["within_limit_no_whitespace"] else " [OVER]"
                print(
                    f"  - answer {row['answer']} (line {row['line']}): "
                    f"{row['raw_excluding_newlines']} raw / {row['excluding_all_whitespace']} no-ws{status}"
                )
        findings = result["findings"]
        print(f"findings: {len(findings)}")
        for finding in findings:
            location = finding.get("line") or finding.get("sentence") or finding.get("answers") or "-"
            detail = f" {finding['text']}" if "text" in finding else ""
            print(f"- [{finding['category']}] {location}:{detail} {finding['message']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

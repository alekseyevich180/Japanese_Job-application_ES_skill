---
name: japanese-es-writing
description: Drafts, revises, tailors, scores, and interview-tests natural, evidence-based Japanese Entry Sheets (ES) for Chinese-speaking applicants. Use when writing or editing 志望動機, 自己PR, ガクチカ, 研究概要, キャリアプラン, 長所短所, or 面接想定問答, converting Chinese notes into natural Japanese ES prose, tightening character limits, removing AI-like phrasing or translationese, scoring naturalness, or tailoring applications for semiconductor and engineering roles.
argument-hint: "[write|revise|tailor|score|interview] [quick|full|exp] [prompt, file, or notes]"
license: MIT
---

# Japanese ES Writing

Write truthful, company-specific Japanese Entry Sheets that read clearly in a 5-second recruiter scan, show culture and role fit (`カルチャーマッチ`), and sound natural when spoken in an interview.

## Core Principles

1. **Detect with scripts, decide in context (`検出は機械、判断はAI`)**: run linters to flag candidates for review, then decide `revise` or `keep` based on meaning. Do not chase zero findings.
2. **Design before prose (`事後修正より生成時制約`)**: settle the claim, company anchor, and evidence before writing sentences.
3. **Human cadence over templates**: mix short, direct sentences (25–40 chars) with fuller ones (50–75 chars), use concrete everyday verbs over abstract AI verbs, and never stamp the same transition or closing phrase across answers.

## Precedence Rules

When constraints pull against each other, follow this order:

1. **Facts and claim strength**: never invent awards, numbers, roles, products, strategies, or role pain points; never inflate certainty (`工夫した` is not `確立した`). If evidence is thin, name the gap instead of covering it with formal wording.
2. **Prompt and character limit**: answer the prompt in the first 1–2 sentences (purpose first for research prompts) and follow the form's counting rule.
3. **Company and culture fit (`カルチャーマッチ`)**: keep `志望動機` centered on the company, cut down to 1–2 selling points, match company and applicant granularity, and stay consistent with prior same-company ES or interview notes.
4. **Applicant voice and false-positive guards**: keep verified terms, intentional contrasts, and any user-provided `style-profile.md`. Matching the applicant's own voice outranks generic style rules.

## Resolve Paths

Resolve `<skill-root>` as the directory containing this `SKILL.md`; do not assume the current working directory.

- ES references: `<skill-root>/references/`
- Upstream Natural Japanese core: `<skill-root>/vendor/natural-japanese/`
- ES linter: `<skill-root>/scripts/quality/es_lint.py`
- Authorized web helper: `<skill-root>/scripts/research/auth_fetch.py`

## Operations and Modes

### Operations

- `write`: draft from notes or convert Chinese material into Japanese ES prose.
- `revise`: tighten an existing draft without changing facts, claim strength, or voice.
- `tailor`: anchor an answer to a verified business unit, product or process, role pain point, and company culture.
- `score`: diagnose naturalness without rewriting (read `vendor/natural-japanese/references/diagnose.md` first; do not rewrite unless asked).
- `interview`: derive spoken answers and likely follow-up questions from the ES.

### Modes

- `quick` *(default)*: single ordinary answer. Design mentally, draft under constraints, run `es_lint.py` plus upstream `lint.py` (do not skip lint on short drafts), judge findings once, and run the recruiter and aloud-read check.
- `full`: multi-answer company ES, careful review, or major submission. Add `--reading-load`, `outline.py`, `terms.py`, cross-answer closing/opening checks, and a full recruiter check. Do not silently skip steps; offer `quick` if `full` is unnecessary.
- `exp`: opt-in semantic flatness check (`semantic.py`). Warn about the ~1 GB first-run model download and get approval first.

See `references/workflows/naturalness-and-diagnosis.md` for CLI commands, `--baseline` diffing, and scoring.

## Reference Routing

Load only what the request needs. Do not load all of `vendor/` or `source-notes/` by default.

- **Every `write` or `revise`**: `references/es/revision-rules.md`, `references/es/openings-and-endings.md`, and `references/es/anti-patterns.md`.
- **Prompt structure and interview prep**: `references/es/frameworks.md`.
- **Company-specific and `tailor`**: `references/company/tailoring.md` and `references/company/web-research.md`.
- **Chinese-to-Japanese conversion and tone**: `references/workflows/natural-japanese-es.md`, `references/es/japanese-style.md`, `references/es/output-patterns.md`.
- **Semiconductor or engineering roles**: start at `references/semiconductor/index.md` and load only routed files; search `source-notes/` only when curated files miss a specific process, device, or company.
- **Upstream Natural Japanese**: load specific files from `vendor/natural-japanese/references/` only when a mode or lint finding requires them.

## Workflow (Design -> Draft -> Inspect -> Check)

### 1. Gather Material Facts and Check Prior Submissions

Ask only for missing facts that change the answer: exact prompt, company, role, character limit and counting rule, concrete episode, applicant's own action, result, and company evidence.

Before drafting for a company, check any user-supplied or workspace prior ES, past answers, and interview notes for that company so the target business unit, selling points, and episodes never contradict prior submissions. Reuse verified facts from other companies' ES without pasting company-mismatched claims.

### 2. Design Brief (Internal, Before Prose)

Decide four items before writing Japanese sentences:

1. Direct answer (sentences 1–2).
2. 1–2 selling points matched to this company's business and culture (cut unrelated strengths; recruiters scan ES in seconds).
3. Concrete proof (verified episode, or company business unit, product/process, and role pain point).
4. Target closing (concrete habit/learning for experience prompts; post-joining work plus natural collaborative phrasing for `志望動機`, varying wording across answers).

Content rules:

- **Company-centered `志望動機`**: spend the body on the company's business unit, `中期経営計画` priority, product or process, verified role pain point, and post-joining work. Keep personal research to at most one concise, granularity-matched sentence (or omit it), leaving technical detail for 研究概要 and interviews.
- **Granularity alignment**: pair a concrete business unit or process on the company side with a concrete stage or task on the applicant side. Never write 「技術力が高い」「業界をリードする」「研究経験を活かしたい」.
- **Culture match with fixed episodes**: for ガクチカ, 失敗経験, and interviews, keep verified episodes fixed and highlight the facet that fits `求める人物像` or `行動指針`.
- **STAR as a checklist, not a template**: spend characters on choices, judgments, and actions; compress routine background and instrument lists into one sentence.

### 3. Research and Source Boundaries

Finish company research before drafting or interview prep:

- **Official primary sources** (company site, recruiting/JD, `中期経営計画`, IR, official employee interviews): authoritative for business units, strategy, products, processes, and numbers.
- **Briefings, roundtables, and review sites (e.g., OpenWork)**: use only to understand real role pain points. Never cite review sites or口コミ in an ES, never write unverified internal claims, and never invent pain points when a site requires login; ask the user for notes instead.
- **Authorized helpers**: run `scripts/research/auth_fetch.py` or `es-research/onecareer/` only with user-authorized access. Never bypass CAPTCHA, paywalls, logins, or rate limits, and never copy another candidate's ES.

### 4. Semiconductor Guardrails (When Applicable)

- Identify the company's actual value-chain position before arguing fit.
- Connect experience through a scientific or operational mechanism (surface reaction, interface, transport, plasma, optics, heat, reliability, yield, metrology, simulation, data workflow), not tool lists (`DFT, MD, XPS, Python, COMSOL`).
- State transfer honestly (`direct` / `adjacent` / `developmental`) and note what must still be learned.
- Use Japanese industry terms (`歩留まり`, `成膜`, `リソグラフィ`, `エッチング`, `洗浄`, `検査・計測`, `前駆体`, `プロセスウィンドウ`); remove Chinese terms (`良率`, `制程`, `光刻`, `刻蚀`, `调控`, `落地`).

### 5. Inspect, Decide, and Recruiter Check

1. Run upstream `lint.py --genre business` and `scripts/quality/es_lint.py` (add `--semiconductor`, `--limit N`, `--single-answer`, or `--allow` as needed).
2. Classify each material finding in a short internal ledger: `revise` (vague, repetitive, translated, overclaimed, hard to parse) or `keep` (accurate and natural in context).
3. Run a final recruiter and naturalness check before replying:
   - *5-second scan*: are the direct answer and 1–2 selling points clear right away?
   - *Competitor swap*: remove the company name; would this still work unchanged for a rival?
   - *Anti-pattern pass*: check `references/es/anti-patterns.md` and ask what still sounds like AI prose, textbook templates, or Chinese translationese.
   - *Aloud check*: read once aloud; check rhythm, closing-verb variety, and whether the applicant could actually say these sentences in an interview.
4. Remove temporary lint JSONs or scratch drafts unless the user asked to keep them.

## Personal Style Profile

If a user-specified `style-profile.md` exists, read it and match its cadence and vocabulary within ES conventions. Do not create one automatically. When asked to build one, use `vendor/natural-japanese/assets/style-profile-template.md` on 3–5 samples, record tendencies with uncertainty, and keep avoided expressions at the narrowest phrase level.

## Output Defaults

Default to natural Japanese ES prose; add short Chinese notes only when they clarify structure, rationale, terminology, or gaps.

For `write`, `revise`, or `tailor`:

1. **完成稿** or **修正版**
2. **文字数** (noting counting convention when a limit applies)
3. **改善ポイント** or **主な修正点** (short bullets)
4. **不足情報・確認事項** *(only when missing facts weaken the answer)*

For `score`, follow `vendor/natural-japanese/references/diagnose.md`.

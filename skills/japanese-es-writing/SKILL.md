---
name: japanese-es-writing
description: Drafts, revises, tailors, scores, and interview-tests natural, evidence-based Japanese Entry Sheets (ES) for Chinese-speaking applicants. Use when writing or editing 志望動機, 自己PR, ガクチカ, 研究概要, キャリアプラン, 長所短所, or 面接想定問答, converting Chinese notes into natural Japanese ES prose, tightening character limits, removing AI-like phrasing or translationese, scoring naturalness, or tailoring applications for semiconductor and engineering roles.
argument-hint: "[write|revise|tailor|score|interview] [quick|full|exp] [prompt, file, or notes]"
license: MIT
---

# Japanese ES Writing

Produce truthful, company-specific Japanese Entry Sheets that pass a 5-second recruiter scan, demonstrate culture and role fit (`カルチャーマッチ`), and hold up under oral interview follow-ups.

## Design Philosophy

1. **Mechanical detection, contextual judgment (`検出は機械、判断はAI`)**: run deterministic linters to surface suspects, then judge each finding in context (`revise` vs `keep`). Never chase zero findings.
2. **Generation-time constraints beat post-hoc scrubbing (`事後修正より生成時制約`)**: lock the claim, company anchor, and evidence before writing prose.

## What to Protect (Strict Precedence)

When constraints conflict, enforce them in this order:

1. **Factual fidelity & claim strength**: never invent awards, numbers, roles, products, company strategies, or role pain points; never inflate certainty (`工夫した` ≠ `確立した`). If evidence is thin, name the gap instead of decorating it.
2. **Exact prompt & character limit**: answer the prompt in sentences 1–2 (purpose first for research prompts) and obey the form's counting convention.
3. **Company & culture fit (`カルチャーマッチ`)**: keep `志望動機` company-centered, apply subtraction (1–2 company-aligned selling points), align company/applicant granularity, and stay consistent with prior same-company ES or interview notes.
4. **Applicant voice & false-positive guards**: preserve verified terminology, deliberate contrasts, and any user-provided `style-profile.md`. Matching the applicant's authentic voice outranks generic style scrubbing.

## Resolve Paths

Resolve `<skill-root>` as the directory containing this `SKILL.md`; never assume the current working directory.

- ES references: `<skill-root>/references/`
- Upstream Natural Japanese core: `<skill-root>/vendor/natural-japanese/`
- ES linter: `<skill-root>/scripts/quality/es_lint.py`
- Authorized web helper: `<skill-root>/scripts/research/auth_fetch.py`

## Invocation Contract

### Operations

- `write`: draft from notes or convert Chinese material into Japanese ES prose.
- `revise`: tighten an existing draft without altering facts, claim strength, or voice.
- `tailor`: anchor an answer to a verified business unit, product/process, role pain point, and company culture.
- `score`: diagnose naturalness without rewriting (read `vendor/natural-japanese/references/diagnose.md` first; never rewrite unless asked).
- `interview`: derive structured oral answers and sharp follow-up questions from the ES.

### Modes

- `quick` *(default)*: single ordinary answer. Design mentally, draft under constraints, run `es_lint.py` plus upstream `lint.py` (never skip lint even on short drafts), judge findings once, run the aloud & recruiter self-audit.
- `full`: multi-answer company ES, explicitly thorough review, or high-stakes submission. Add `--reading-load`, `outline.py`, `terms.py`, cross-answer closing/opening checks, and full adversarial recruiter audit. Do not silently drop steps; offer `quick` if `full` is unnecessary.
- `exp`: opt-in semantic flatness check (`semantic.py`). Warn about the ~1 GB first-run model download and obtain approval before running.

See `references/workflows/naturalness-and-diagnosis.md` for exact CLI commands, `--baseline` diffing, and scoring rules.

## Route References Progressively

Load only what the current request needs. Never load the entire `vendor/` or `source-notes/` directory by default.

- **Every `write` / `revise`**: `references/es/revision-rules.md`, `references/es/openings-and-endings.md`, and `references/es/anti-patterns.md` (named Before/After patterns & false-positive guards).
- **Prompt structure & interview prep**: `references/es/frameworks.md`.
- **Company-specific & `tailor`**: `references/company/tailoring.md` and `references/company/web-research.md`.
- **Chinese-to-Japanese conversion & tone**: `references/workflows/natural-japanese-es.md`, `references/es/japanese-style.md`, `references/es/output-patterns.md`.
- **Semiconductor / engineering roles**: start at `references/semiconductor/index.md` and load only the routed files; search `source-notes/` only when curated references miss a specific process, device, or company.
- **Upstream Natural Japanese**: load specific files from `vendor/natural-japanese/references/` only when a mode or lint finding calls for them.

## Execution Pipeline (Design → Draft → Inspect → Audit)

### 1. Gather Material Facts & Check Consistency

Ask only for missing facts that materially change the answer: exact prompt, company, role, character limit and counting rule, concrete episode, applicant's own action, result, and company evidence.

Before drafting for a company, check any user-supplied or workspace prior ES, past answers, and interview notes for that company so target business unit, selling points, and episodes never contradict prior submissions. Reuse verified facts from other companies' ES without pasting company-mismatched claims.

### 2. Design Brief (Internal, Before Prose)

Lock four items before writing a single Japanese sentence:

1. **Direct answer** (sentences 1–2).
2. **1–2 selling points** fitted to this company's business and culture (cut unrelated strengths; recruiters scan ES in seconds).
3. **Concrete proof** (verified episode or company business unit, product/process, and role pain point).
4. **Target closing** (concrete learning for experience prompts; post-joining action + collaborative attitude 「〜の皆様と共に〜したいです」 for `志望動機`).

Core content rules:

- **Company-centered `志望動機`**: build the body around the company's business unit, `中期経営計画` priority, product/process, verified role pain point, and post-joining work. Cap personal research at **one concise, granularity-matched sentence** (or omit it), leaving technical depth for 研究概要 and interviews.
- **Granularity alignment**: pair a concrete business unit/process on the company side with a concrete stage/task on the applicant side—never 「技術力が高い」「業界をリードする」「研究経験を活かしたい」.
- **Culture match without swapping episodes**: for ガクチカ, 失敗経験, and interviews, keep verified episodes fixed and select which facet to highlight based on `求める人物像` / `行動指針`.
- **STAR is a checklist, not a 5-sentence mold**: spend characters on choices, judgments, and actions; compress routine background and instrument lists into one sentence.

### 3. Research & Source Boundaries

Complete company research before drafting or interview prep:

- **Official primary sources** (company site, recruiting/JD, `中期経営計画`, IR, official employee interviews): authoritative for BUs, strategy, products, processes, and numbers.
- **Briefings / roundtables & review sites (e.g., OpenWork)**: use only to understand real role pain points. **Never** cite review sites or口コミ in an ES, **never** include unverified internal claims, and **never** fabricate role pain points when login-gated—ask the user for notes instead.
- **Authorized helpers**: run `scripts/research/auth_fetch.py` or `es-research/onecareer/` only with user-authorized access. Never bypass CAPTCHA, paywalls, logins, or rate limits, and never copy another candidate's ES.

### 4. Semiconductor Guardrails (When Applicable)

- Identify the company's actual value-chain position before arguing fit.
- Connect experience via a concrete scientific or operational mechanism (surface reaction, interface, transport, plasma, optics, heat, reliability, yield, metrology, simulation, data workflow), not tool inventories (`DFT, MD, XPS, Python, COMSOL`).
- Label transfer honestly (`direct` / `adjacent` / `developmental`) and state what still needs learning.
- Use native Japanese industry terms (`歩留まり`, `成膜`, `リソグラフィ`, `エッチング`, `洗浄`, `検査・計測`, `前駆体`, `プロセスウィンドウ`); eliminate Chinese leakage (`良率`, `制程`, `光刻`, `刻蚀`, `调控`, `落地`).

### 5. Inspect, Decide & Adversarial Self-Audit

1. Run upstream `lint.py --genre business` and `scripts/quality/es_lint.py` (add `--semiconductor`, `--limit N`, `--single-answer`, or `--allow` as needed).
2. Classify each material finding in a brief internal ledger: `revise` (vague, repetitive, translated, overclaimed, hard to parse) vs `keep` (accurate and natural in context).
3. Run a final **Adversarial Recruiter Audit** before replying:
   - *5-second scan*: are the direct answer and 1–2 selling points immediately clear?
   - *Competitor swap*: remove the company name—could this be sent unchanged to a rival?
   - *Anti-pattern pass*: check `references/es/anti-patterns.md` and ask: *"What still sounds like AI boilerplate or Chinese translationese?"*
   - *Aloud check*: does this sound natural and defensible when spoken in a Japanese interview?
4. Delete temporary lint JSONs or scratch drafts unless the user asked to keep them.

## Personal Style Profile

If a user-specified `style-profile.md` exists, read it and match its cadence and vocabulary within ES conventions. Do not auto-create one. When asked to build one, use `vendor/natural-japanese/assets/style-profile-template.md` on 3–5 samples, record tendencies with uncertainty, and keep avoided expressions at the narrowest phrase level.

## Output Defaults

Default to natural Japanese ES prose; add concise Chinese notes only when helpful for structure, rationale, terminology, or gaps.

For `write` / `revise` / `tailor`:

1. **完成稿** or **修正版**
2. **文字数** (noting counting convention when a limit is given)
3. **改善ポイント** or **主な修正点** (concise bullets)
4. **不足情報・確認事項** *(only when missing facts materially weaken the answer)*

For `score`, follow `vendor/natural-japanese/references/diagnose.md`.

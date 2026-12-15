---
name: japanese-es-writing
description: Draft, revise, translate, diagnose, and tailor natural, evidence-based Japanese job-hunting Entry Sheets for Chinese-speaking applicants. Use for 志望動機, 自己PR, ガクチカ, 研究概要, キャリアプラン, 長所短所, 面接想定問答, character-limit editing, company and role fit, Chinese-to-Japanese conversion, AI-like or translationese removal, naturalness scoring, and semiconductor applications covering devices, manufacturing, equipment, materials, inspection, test, packaging, EDA/TCAD, simulation, and manufacturing AI.
---

# Japanese ES Writing

Write truthful, company-specific Entry Sheets that are clear on first reading, show genuine culture and role fit (`カルチャーマッチ`) in terms the company recognizes, and sound plausible when spoken in an interview. Combine ES content design with the vendored Natural Japanese workflow: design → draft → deterministic inspection → contextual judgment → convergence.

## Resolve Paths

Resolve `<skill-root>` as the directory containing this `SKILL.md`; do not assume the current working directory.

- ES references: `<skill-root>/references/`
- Natural Japanese upstream snapshot: `<skill-root>/vendor/natural-japanese/`
- ES lint: `<skill-root>/scripts/quality/es_lint.py`
- Authorized web helper: `<skill-root>/scripts/research/auth_fetch.py`

## Identify the Task

Operations:

- `write`: draft from notes or convert Chinese material into Japanese.
- `revise`: improve an existing answer without changing its facts or voice.
- `tailor`: connect an answer to a verified company, role, product, or technical problem.
- `score`: diagnose naturalness without rewriting.
- `interview`: derive likely follow-up questions and answer evidence from the ES.

Modes:

- `quick` is the default for one ordinary answer.
- `full` is for several connected answers, an explicitly careful review, or a high-stakes submission.
- `exp` is opt-in semantic analysis with a large first-use model download; explain the cost and obtain required network approval.

Read `references/workflows/naturalness-and-diagnosis.md` for mode steps, commands, scoring, and convergence. If the user asks only for diagnosis or a score, do not rewrite unless separately requested.

## Gather Only Material Information

Ask only for missing facts that materially affect the answer: exact prompt, company, role, character limit and counting convention, concrete experience, the applicant's own action, result, intended strength, and company evidence. Proceed when enough information exists and state any consequential assumption briefly.

Never invent awards, numbers, internships, leadership roles, research results, deployed systems, company facts, product names, or motivations. When evidence is weak, identify what is missing instead of covering the gap with formal language.

## Route References Progressively

Load only the files required by the request.

### ES content and presentation

- `references/es/revision-rules.md`: default content, grammar, register, and naturalness rules learned from a professional tutor's revisions (「、」 instead of 「・」, full names for material abbreviations, past tense for finished experiences, 「私は」 at most once, no AI-sounding words), each mapped to an `es_lint` category. Read it for every `write` and `revise`.
- `references/es/openings-and-endings.md`: first and last sentences by prompt type (purpose-first research openings, concrete-learning and company-link endings), learned from the same revisions. Read it whenever drafting or revising a full answer.
- `references/es/frameworks.md`: 志望動機, 自己PR, ガクチカ, 研究概要, and interview structures.
- `references/es/japanese-style.md`: baseline written tone and sentence control.
- `references/es/output-patterns.md`: response formats, variants, and count presentation.
- `references/workflows/natural-japanese-es.md`: Chinese-to-Japanese conversion and short-form ES naturalness.

### Company tailoring and research

- `references/company/tailoring.md`: culture match, company-centered 志望動機, subtraction (1–2 selling points), BU/process anchoring, granularity alignment, and role pain points. Read it for every `tailor`, 志望動機, or company-specific draft.
- `references/company/web-research.md`: official recruiting/IR/中期経営計画 research, review-site boundaries (never cite OpenWork/口コミ), authorized fetching, and OneCareer handling.

### Semiconductor applications

When the company, role, research, or prompt is semiconductor-related, first read `references/semiconductor/index.md`, then load only the relevant files it routes:

- industry/value-chain reasoning;
- role and evidence matching;
- Japanese–Chinese technical terminology;
- semiconductor-specific ES and interview construction.

Do not load the four large `source-notes/` files by default. Search one only when a specific process, device, company, simulation domain, or material is missing from the curated references.

### Natural Japanese core

Use the vendored core for generation constraints, deterministic inspection, readability, diagnosis, and style profiling. Read detailed upstream references only when the workflow or a finding calls for them; do not load the entire vendor directory.

## Build the Answer

Before drafting, establish internally:

1. The direct answer to the recruiting prompt.
2. The 1–2 selling points that best fit this company's business and culture (do subtraction: recruiters scan each ES in seconds, so cut unrelated strengths and episodes).
3. The concrete episode or verified company evidence that supports the answer.
4. For company-specific prompts, the verified business unit, product or process, role pain point (if available), and collaborative contribution.

Core content principles:

- **Company-centered 志望動機**: center the body on the company's specific business unit, strategy (`中期経営計画`), products or processes, real role pain points, and post-joining work. Do not expand personal research details in 志望動機—keep any self-link to at most one concise sentence matched to a concrete stage (or omit it), leaving research depth for 研究概要 and interviews. Close with concrete post-joining action and eagerness to work with the company's people (e.g., 「〜の皆様と共に〜したいです」).
- **Granularity alignment**: anchor the company side to a concrete business unit, product, or process—never generic praise such as 「技術力が高い」 or 「業界をリードする」. Match the applicant side to the same granularity by naming the specific stage where the experience applies, never vague lines like 「研究経験を活かしたい」.
- **Culture match without swapping facts**: Japanese recruiting evaluates whether the applicant's thinking and style fit the company (`カルチャーマッチ`), not just credentials or technical ability. For ガクチカ, 失敗経験, and interview prep, keep verified episodes fixed and choose which facet to emphasize based on the company's `求める人物像`, `行動指針`, or理念.
- **Prior-material consistency**: before writing for a company, check any user-provided or workspace prior ES for the same company, past answers, and interview notes so episodes, target business unit, selling points, and facts stay consistent and never contradict prior submissions. Reuse verified facts from other companies' ES without pasting company-mismatched content.

Use frameworks such as STAR as evidence checklists, not sentence templates. Spend characters on choices, actions, technical judgments, and results; compress routine background. Keep the applicant modest but not passive, and confident without unsupported certainty.

Use this priority when constraints conflict:

1. Factual fidelity and company accuracy.
2. Answering the exact prompt.
3. Character limit.
4. Claim–evidence–contribution logic.
5. Naturalness and readability.
6. Stylistic variety.

Default to Japanese output unless the user requests Chinese explanation. Add concise Chinese notes only when they explain structure, changes, terminology, or missing evidence.

## Semiconductor-Specific Guardrails

- Identify the company's actual value-chain position before describing fit.
- Name a process, material, device, product function, customer problem, or role rather than praising 「高い技術力」 or 「最先端技術」.
- Connect the applicant's experience through a scientific or operational mechanism: surface reaction, interface, transport, plasma, optics, heat, reliability, yield, metrology, simulation, data workflow, or another supported link.
- Distinguish direct, adjacent, and developmental fit. State what transfers and what must still be learned.
- Explain what a method enabled; do not inventory DFT, MD, MLIP, XPS, Python, TCAD, COMSOL, Ansys, or AI tools without a problem and result.
- Use Japanese industry terms such as 歩留まり, 成膜, リソグラフィ, エッチング, 洗浄, 検査・計測, 前駆体, and プロセスウィンドウ. Do not leave Chinese terms such as 良率, 制程, 光刻, 刻蚀, 调控, or 落地 in Japanese prose.
- Verify current product portfolios, strategies, recruiting titles, market claims, plant plans, and numerical data through primary sources before using them. Source notes are discovery aids, not final evidence.

## Personal Style Profile

If a user-specified `style-profile.md` exists, read it and preserve the applicant's vocabulary, viewpoint, and rhythm within ES conventions. Do not create one automatically.

When explicitly asked to learn the user's style, use `vendor/natural-japanese/assets/style-profile-template.md` and analyze three to five representative samples. Record tendencies with uncertainty. Keep individual disliked expressions in the profile at the narrowest phrase level; never convert one user's preference into a universal ban.

## Research and External Data

Complete company research before drafting company-specific ES or preparing interviews; culture match depends on accurate company understanding.

- **Official primary sources**: verify business units, strategies (`中期経営計画`), products, processes, recruiting roles, IR data, and official employee interviews against current official pages. Browse when current accuracy matters.
- **Role pain points and review sites**: employee interviews, briefing/roundtable notes (説明会・座談会), and review sites (e.g., OpenWork) may be used to understand concrete role difficulties and workplace realities. Never cite review sites or口コミ inside an ES, and never write unverified internal claims. When a review site requires login, ask the user for notes or excerpts; when information is missing, flag the gap and never fabricate role pain points or employee experiences.
- **Authorized helpers**: use `scripts/research/auth_fetch.py` only when the user requests fetching and supplies or agrees to configure authorized credentials. Use the independent `es-research/onecareer/` module for OneCareer collection. Never bypass CAPTCHA, paywalls, access controls, or rate limits, and never reproduce another candidate's ES verbatim.

## Inspect and Converge

Run both Natural Japanese and ES-specific lint as directed by `references/workflows/naturalness-and-diagnosis.md`. Findings are review targets, not automatic errors. Preserve concrete facts, necessary terminology, deliberate contrasts, and applicant-specific voice when they are justified.

For semiconductor research summaries or technical roles, also use the upstream terminology extractor during full review. Check that the first occurrence of a specialist term is understandable to a general recruiter.

## Final Quality Gate

- The first one or two sentences answer the exact prompt; research answers state the purpose first.
- The last one or two sentences give a concrete learning or a company-specific link, not a summary, and closing verbs vary across answers.
- For 志望動機, the body stays company-centered (specific BU/product/process, verified role pain point when available, at most one granularity-matched sentence on personal research if any, and a collaborative closing such as 「〜の皆様と共に〜したいです」).
- Subtraction was applied: each answer focuses on 1–2 company-aligned selling points rather than listing every strength.
- Claims, episodes, target business unit, and selling points are consistent with any prior ES or interview notes for the same company.
- The rules in `references/es/revision-rules.md` were applied: lists use 「、」 or 「や」, material and reaction abbreviations have a full name at first use, finished experiences are in the past tense, 「私は」 appears at most once, and claims do not exceed the facts.
- The strongest evidence receives the most space.
- The applicant's action is distinguishable from the team's action.
- Results and company claims remain supported; no review sites (OpenWork/口コミ) are cited and no unverified internal claims or fabricated role pain points appear.
- Company-specific text could not be pasted unchanged into a competitor's ES.
- For semiconductor applications, the value-chain position, technical problem, role, and transfer mechanism are coherent.
- Technical terms are correct, consistent, and no denser than the reader needs.
- Translationese, repeated molds, nominalization, long modifiers, vague demonstratives, and monotonous endings were reviewed in context.
- Character count follows the target form's convention.
- The final answer sounds plausible in an interview.

## Output Defaults

For drafting or revision, provide:

1. 完成稿 or 修正版
2. Character count when relevant
3. 改善ポイント or 主な修正点
4. Material missing information, only when it would strengthen the answer

For `score`, use the vendored diagnosis format instead.

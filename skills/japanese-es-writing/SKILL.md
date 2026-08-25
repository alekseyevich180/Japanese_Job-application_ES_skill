---
name: japanese-es-writing
description: Draft, revise, translate, diagnose, and tailor natural, evidence-based Japanese job-hunting Entry Sheets for Chinese-speaking applicants. Use for 志望動機, 自己PR, ガクチカ, 研究概要, キャリアプラン, 長所短所, 面接想定問答, character-limit editing, company and role fit, Chinese-to-Japanese conversion, AI-like or translationese removal, and science, engineering, R&D, manufacturing, semiconductor, IT, software, data, AI, and simulation roles.
---

# Japanese ES Writing

Write truthful, company-specific Entry Sheets that are clear on first reading and plausible when spoken by the applicant in an interview. Combine ES content design with the vendored Natural Japanese workflow: design → draft → deterministic inspection → contextual judgment → convergence.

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

- `references/es/frameworks.md`: 志望動機, 自己PR, ガクチカ, 研究概要, and interview structures.
- `references/es/japanese-style.md`: baseline written tone and sentence control.
- `references/es/output-patterns.md`: response formats, variants, and count presentation.
- `references/workflows/natural-japanese-es.md`: Chinese-to-Japanese conversion and short-form ES naturalness.

### Company tailoring and research

- `references/company/tailoring.md`: company, industry, and role differentiation.
- `references/company/web-research.md`: official recruiting/product research, authorized fetching, and OneCareer handling.

### Science, engineering, R&D, and IT applications

When the target is a technical, R&D, manufacturing, equipment, process, quality, IT, software, data, AI, simulation, or technical-sales role, first read `references/science-engineering/index.md`. It routes to:

- recurring prompt patterns observed across the user's completed applications;
- role-specific evidence and writing logic;
- industry-specific differentiation;
- a company coverage map for the supplied application corpus;
- source use rules for official pages, ONE CAREER, 就活会議, OpenWork, and other Japanese career sites.

Treat the company map as a research index, not a current-fact database. Verify the current recruiting course, role title, product portfolio, strategy, and numerical claims before company-specific writing.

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
2. The concrete episode or fact that supports it.
3. What the recruiter should understand about the applicant.
4. For company-specific prompts, the verified company/role connection.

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

For current company-specific claims, prefer official company, product, recruiting, investor-relations, and job-description pages. Browse when current accuracy matters.

Use `scripts/research/auth_fetch.py` only when the user requests fetching and supplies or agrees to configure authorized credentials. Use the independent `es-research/onecareer/` module for OneCareer collection. Never bypass CAPTCHA, paywalls, access controls, or rate limits, and never reproduce another candidate's ES verbatim.

## Inspect and Converge

Run both Natural Japanese and ES-specific lint as directed by `references/workflows/naturalness-and-diagnosis.md`. Findings are review targets, not automatic errors. Preserve concrete facts, necessary terminology, deliberate contrasts, and applicant-specific voice when they are justified.

For semiconductor research summaries or technical roles, also use the upstream terminology extractor during full review. Check that the first occurrence of a specialist term is understandable to a general recruiter.

## Final Quality Gate

- The first one or two sentences answer the exact prompt.
- The strongest evidence receives the most space.
- The applicant's action is distinguishable from the team's action.
- Results and company claims remain supported.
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

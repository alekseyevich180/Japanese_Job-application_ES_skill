---
name: company
description: Researches and structures company-specific Japanese ES strategy for science and engineering applicants targeting technical, R&D, manufacturing, equipment, process, quality, IT, software, data, AI, simulation, or technical-sales roles. Use when mapping a company's business units and value-chain position, comparing competitors, classifying direct/adjacent/developmental fit, analyzing historical technical ES prompts, or building a Company & Culture Fit Brief before drafting. Do not use for ordinary nontechnical Japanese prose polishing.
argument-hint: "[map|compare|fit|prompt|strategy|research] [company, role, or notes]"
license: MIT
---

# Company: Science and Engineering ES Research

Build verified, company-centered strategy for science and engineering ES before drafting Japanese prose. This skill handles company, business-unit, role-pain-point, and technical-fit analysis; pair it with `japanese-es-writing` when writing the Japanese ES.

## Scope Boundary

Activate when both are true:

1. The applicant targets a science, engineering, technical, R&D, manufacturing, equipment, process, quality, IT, data, AI, simulation, or technical-sales role.
2. The task needs company, business-unit, competitor, role-fit, or technical-prompt analysis.

Do not activate just because a general ES mentions a company name. Use `japanese-es-writing` alone for ordinary drafting, polishing, or naturalness scoring.

## Source Precedence

1. **Prior same-company ES and interview notes** (if supplied): keep target business unit, selling points, and episodes consistent.
2. **Official primary sources** (company site, recruiting/JD pages, `中期経営計画`, IR reports, product specs, official employee interviews): authoritative for business units, strategy, products, processes, `求める人物像`, `行動指針`, and numbers.
3. **Briefings and roundtables (説明会・座談会)**: strong evidence for daily work and team expectations.
4. **Career and review sites (ONE CAREER, 就活会議, OpenWork)**: use ONE CAREER and 就活会議 for historical prompts (keep year and role attached). Use OpenWork only to form hypotheses about real role pain points and workplace realities. Never cite review sites in an ES, never treat employee reviews as official fact, and never invent pain points when a site requires login.

Never bypass logins, CAPTCHA, paywalls, robots restrictions, or rate limits. Never copy another applicant's ES verbatim.

## Resolve Paths

Resolve `<skill-root>` as the directory containing this `SKILL.md`:

- Reference router: `<skill-root>/references/index.md`
- Company coverage: `<skill-root>/references/company-index.md`
- Role playbooks: `<skill-root>/references/role-playbooks.md`
- Industry tailoring: `<skill-root>/references/industry-tailoring.md`
- Corpus findings: `<skill-root>/references/corpus-findings.md`
- Source method: `<skill-root>/references/source-method.md`

## Operations

- `map`: identify the company's value-chain position, target business unit, and technical tracks.
- `compare`: separate the target from direct competitors on verifiable business, product, or process axes.
- `fit`: classify applicant evidence as `direct`, `adjacent`, or `developmental` fit without exaggeration.
- `prompt`: diagnose what a historical or current technical ES question tests.
- `strategy`: narrow to 1–2 company-aligned selling points and design a company-centered ES argument with cross-answer consistency.
- `research`: gather current official and permitted career-site evidence within access limits.

Read `references/index.md`, then load only the files routed for the chosen operation.

## Company-Centered Technical Fit Formula

Anchor the argument on the company first, then match applicant granularity:

```text
verified BU / strategy / product / process
-> target role content & concrete role pain point
-> 1–2 company-aligned selling points (cut the rest)
-> granularity-matched applicant evidence (direct / adjacent / developmental; max 1 sentence in 志望動機)
-> post-joining action + learning gap
```

Tool names (`COMSOL`, `Python`, `VASP`, `SEM`) are not evidence. State what physical, engineering, or operational question was solved, what the applicant judged, and why that workflow transfers. An honest `adjacent` fit with a clear learning path beats an inflated `direct` claim.

## Output Deliverable: Company & Culture Fit Brief

For research or strategy requests, return a short, reusable brief:

1. **Target & Freshness**: company, specific business unit, exact recruiting track/role, research date.
2. **Business & Process Anchor**: verified product, process, or `中期経営計画` priority that separates this company from rivals.
3. **Role Pain Points & Culture Cues**: concrete role challenges (tagged by source: official interview / briefing / unquoted review hypothesis) plus `求める人物像` / `行動指針`.
4. **Fit Classification (1–2 Selling Points)**: `direct` / `adjacent` / `developmental`, granularity-matched transfer stage, and explicit learning gap.
5. **Recommended ES Architecture**: company-centered `志望動機` angle (personal research at most 1 sentence) and which episode facets to highlight in `ガクチカ` / `自己PR`.
6. **Verification Gaps & Official Links**: missing facts or login-gated sources the user should verify before drafting.

When drafting Japanese ES prose from this brief, hand off to `japanese-es-writing`.

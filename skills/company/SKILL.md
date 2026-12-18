---
name: company
description: Researches and structures company-specific Japanese ES strategy for science and engineering applicants targeting technical, R&D, manufacturing, equipment, process, quality, IT, software, data, AI, simulation, or technical-sales roles. Use when mapping a company's business units and value-chain position, comparing competitors, classifying direct/adjacent/developmental fit, analyzing historical technical ES prompts, or building a Company & Culture Fit Brief before drafting. Do not use for ordinary nontechnical Japanese prose polishing.
argument-hint: "[map|compare|fit|prompt|strategy|research] [company, role, or notes]"
license: MIT
---

# Company: Science and Engineering ES Research

Build verified, company-centered strategy for science and engineering ES before drafting Japanese prose. This skill owns company, business-unit, role-pain-point, and technical-fit reasoning; pair it with `japanese-es-writing` when producing the finished Japanese ES.

## Scope Boundary

Activate when **both** hold:

1. The applicant targets a science, engineering, technical, R&D, manufacturing, equipment, process, quality, IT, data, AI, simulation, or technical-sales role.
2. The task requires company, business-unit, competitor, role-fit, or technical-prompt analysis.

Do not activate solely because a general ES mentions a company name—use `japanese-es-writing` alone for general prose drafting, polishing, or naturalness scoring.

## Source Precedence (Strict)

1. **Prior same-company ES & interview notes** (if supplied): preserve consistency of target business unit, selling points, and episodes.
2. **Official primary sources** (company site, recruiting/JD pages, `中期経営計画`, IR reports, product specs, official employee interviews): authoritative for business units, strategy, products, processes, `求める人物像`, `行動指針`, and numbers.
3. **Briefings & roundtables (説明会・座談会)**: strong evidence for daily work content and team expectations.
4. **Career & review sites (ONE CAREER, 就活会議, OpenWork)**: use ONE CAREER / 就活会議 for historical prompt discovery (preserve year and role); use OpenWork **strictly** to form hypotheses about real role pain points and workplace realities—**never** cite review sites in an ES, never treat employee reviews as official fact, and never fabricate pain points when login-gated.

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
- `compare`: differentiate the target from direct competitors on verifiable business, product, or process axes.
- `fit`: classify applicant evidence as `direct`, `adjacent`, or `developmental` fit—honestly and without exaggeration.
- `prompt`: diagnose what a historical or current technical ES question is actually evaluating.
- `strategy`: narrow to 1–2 company-aligned selling points and design a company-centered ES argument plus cross-answer consistency.
- `research`: gather current official and permitted career-site evidence within access boundaries.

Read `references/index.md`, then load only the files routed for the chosen operation.

## Company-Centered Technical Fit Formula

Anchor the strategy on the company first, then align applicant granularity:

```text
verified BU / strategy / product / process
-> target role content & concrete role pain point
-> 1–2 company-aligned selling points (do subtraction)
-> granularity-matched applicant evidence (direct / adjacent / developmental; max 1 sentence in 志望動機)
-> post-joining action + learning gap
```

Tool names (`COMSOL`, `Python`, `VASP`, `SEM`) are not evidence. State what physical, engineering, or operational question was solved, what the applicant judged, and why that workflow transfers. A calibrated `adjacent` fit with a clear learning path beats an inflated `direct` claim.

## Output Deliverable: Company & Culture Fit Brief

For research or strategy requests, return a concise, reusable brief:

1. **Target & Freshness**: company, specific business unit, exact recruiting track/role, research date.
2. **Business & Process Anchor**: verified product, process, or `中期経営計画` priority that distinguishes this company from rivals.
3. **Role Pain Points & Culture Cues**: concrete role challenges (tagged by source: official interview / briefing / unquoted review hypothesis) + `求める人物像` / `行動指針`.
4. **Fit Classification (1–2 Selling Points Only)**: `direct` / `adjacent` / `developmental`, granularity-matched transfer stage, and explicit learning gap.
5. **Recommended ES Architecture**: company-centered `志望動機` angle (keeping personal research ≤1 sentence) and which episode facets to highlight in `ガクチカ` / `自己PR`.
6. **Verification Gaps & Official Links**: missing facts or login-gated sources the user should verify before drafting.

When drafting Japanese ES prose from this brief, hand off to `japanese-es-writing`.

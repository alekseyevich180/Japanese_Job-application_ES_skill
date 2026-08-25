---
name: company
description: Research and structure company-specific Japanese ES strategy for science and engineering students applying to technical, R&D, manufacturing, equipment, process, quality, IT, software, data, AI, simulation, or technical-sales roles. Use for technical-company comparison, role-fit analysis, research-to-job evidence mapping, historical prompt analysis, and science/engineering ES knowledge-base work. Do not use for ordinary nontechnical Japanese ES polishing.
---

# Company: Science and Engineering ES Research

Build evidence-based company and role strategy for science and engineering applicants. This skill owns technical-company research and job-fit reasoning; it does not replace general Japanese prose editing.

## Scope boundary

Use this skill when both are true:

1. The applicant is targeting a science, engineering, technical, R&D, manufacturing, IT, data, AI, simulation, or closely related role.
2. The task needs company, industry, role, or technical-prompt reasoning.

Do not activate it merely because an ordinary ES mentions a company. For general 志望動機, 自己PR, ガクチカ, language polishing, or naturalness checks without a technical-role dimension, use `japanese-es-writing` alone.

When the user wants a finished Japanese answer, combine the research and evidence logic from this skill with `japanese-es-writing`. For research-only comparison or knowledge-base maintenance, this skill is sufficient.

## Resolve paths

Resolve `<skill-root>` as the directory containing this `SKILL.md`.

- Reference router: `<skill-root>/references/index.md`
- Company coverage: `<skill-root>/references/company-index.md`
- Role playbooks: `<skill-root>/references/role-playbooks.md`
- Industry tailoring: `<skill-root>/references/industry-tailoring.md`
- Corpus findings: `<skill-root>/references/corpus-findings.md`
- Source method: `<skill-root>/references/source-method.md`

## Select the operation

- `map`: identify the company, industry position, and relevant technical tracks.
- `compare`: distinguish the target from direct competitors using supported evidence.
- `fit`: classify applicant evidence as direct, adjacent, or developmental fit.
- `prompt`: analyze what a historical or current technical ES question is testing.
- `strategy`: design the claim, evidence, contribution, and cross-answer consistency before drafting.
- `research`: collect current official and Japanese career-site evidence within access limits.

Read `references/index.md`, then load only the files it routes for the operation.

## Research standard

Use current official recruiting and job pages for role names, work content, requirements, products, strategy, and numerical claims. Use ONE CAREER and 就活会議 for historical prompt and selection-pattern discovery. Use OpenWork only to form hypotheses about work boundaries or organizational experience; do not present employee reviews as official fact.

Never bypass logins, CAPTCHA, paywalls, robots restrictions, or rate limits. Do not copy another applicant's complete ES. Preserve the year and role attached to historical prompts.

## Build technical fit

Establish:

```text
technical or user problem -> applicant evidence -> transfer mechanism -> role-specific contribution -> learning gap
```

Tool names are not evidence. Explain the applicant's judgment, what the method enabled, how the result was checked, and why that work process transfers.

Keep new-graduate claims calibrated. A credible adjacent fit with a clear learning path is stronger than an exaggerated direct match.

## Output defaults

For research or strategy, provide:

1. Target company, exact role/course, and research date
2. Technical work object and problem
3. Applicant fit classification and supporting evidence
4. Company-specific differentiation
5. Recommended ES argument or prompt structure
6. Verification gaps and source links

If drafting Japanese prose, also follow the output and quality rules of `japanese-es-writing`.

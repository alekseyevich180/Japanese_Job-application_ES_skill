# Japanese Career-Source Method

Use sources for different questions. No single site proves company fit.

## Source hierarchy

1. **Official recruiting page and current job/course description** — exact role, eligibility, work content, desired profile, location, and application wording.
2. **Official business, product, R&D, technology, IR, and sustainability pages** — supported company facts and current technical priorities.
3. **ONE CAREER and 就活会議** — historical prompts, selection stages, answer organization, and interview follow-up themes.
4. **OpenWork** — employee-reported hypotheses about work boundaries, collaboration, decision speed, career development, and organization. Treat as subjective and verify recurring themes.
5. **Unistyle, CareerPark, university career-center material, and similar guides** — general writing principles and alternative explanations.

Do not use an employee review to assert an official policy. Do not use an old ES prompt as the current prompt. Do not use a corporate slogan as proof of actual job content.

Official role pages also prevent false equivalence between technical jobs. For example, Mitsui Chemicals distinguishes basic/development research, digital science, process work, and several equipment-engineering tracks; Chugai maps separate roles across research, development, production, and DX. Use the exact employer's taxonomy rather than calling all of them `研究開発`.

- [Mitsui Chemicals: occupations](https://jp.mitsuichemicals.com/jp/career/work/occupations.htm)
- [Chugai Pharmaceutical: jobs and value chain](https://www.chugai-pharm.co.jp/recruit/careers/job/)

## Site-specific use

### ONE CAREER

Use for company- and role-filtered prompt discovery, selection flow, and comparison across graduation years. Extract only:

- prompt text and limit;
- role/course and selection year;
- recurring evidence categories;
- stated writing considerations and interview follow-ups.

Do not copy candidate answers. Public starting points:

- [ONE CAREER](https://www.onecareer.jp/)
- [How to use ONE CAREER](https://www.onecareer.jp/infos/how_to_use)
- [IT and communications ES](https://www.onecareer.jp/experiences/5/entry_sheet)

### 就活会議

Use for role-specific lists, reported `ESを書くときに注意したこと`, company-research comparisons, and interview depth. Separate the platform's company metadata, user reports, and AI-generated labels where the page discloses them.

Examples used in the 2026-08-25 research pass:

- [Tokyo Electron selection research](https://syukatsu-kaigi.jp/companies/111525/screening)
- [DENSO selection research](https://syukatsu-kaigi.jp/companies/51864/screening)
- [Mitsubishi Heavy Industries ES list](https://syukatsu-kaigi.jp/companies/120682/experiences/entry_sheet)
- [Kobayashi Pharmaceutical ES list](https://syukatsu-kaigi.jp/companies/41883/experiences/entry_sheet?content=screening)

### OpenWork

Use reviews to form questions, not conclusions. Filter where possible by comparable function, business unit, employment period, and recentness. Look for patterns across several reviews and compare with official role information or employee interviews.

Public starting point: [OpenWork](https://www.openwork.jp/)

Good output:

```text
Hypothesis: the role may require coordination across research, production, and customers.
Verification needed: official employee story, job description, or event question.
```

Bad output:

```text
OpenWork says the company is siloed, so the ES should criticize the organization.
```

### General writing guides

The research pass found broad agreement on a few useful principles:

- start research summaries with the subject and purpose;
- make the applicant's action and judgment concrete;
- explain specialist content to a non-specialist reader;
- connect learning to the target role only when the transfer is credible;
- use results honestly even when the research is still in progress.

Reference pages:

- [Unistyle: research-content ES structure](https://unistyleinc.com/techniques/1527)
- [CareerPark: technical-role motivation](https://careerpark-agent.jp/column/13702)
- [CareerPark: research content in ES](https://careerpark-agent.jp/column/44863)
- [Unistyle: IT-industry motivation](https://unistyleinc.com/techniques/991)

## Representative company-specific evidence from this research pass

These pages support prompt and selection-pattern discovery. They do not replace current official recruiting pages and are not a complete list of the companies in `company-index.md`.

- Semiconductor/equipment: [Tokyo Electron](https://www.onecareer.jp/companies/6287/selection_summaries), [KIOXIA](https://www.onecareer.jp/companies/7428/experiences/2024/16176/756955), [Resonac](https://www.onecareer.jp/companies/611/experiences/2026/2314?page=2)
- Chemicals/materials: [Mitsui Chemicals](https://www.onecareer.jp/companies/135/experiences/2027/391/1370710), [Tosoh](https://www.onecareer.jp/companies/564/experiences/2025/165807), [Daicel](https://www.onecareer.jp/companies/6232/experiences/2027/13591/1317320)
- Mobility/heavy industry: [Honda](https://www.onecareer.jp/companies/47/experiences/2027/154/1400268), [DENSO](https://syukatsu-kaigi.jp/companies/51864/screening), [Mitsubishi Heavy Industries](https://syukatsu-kaigi.jp/companies/120682/experiences/entry_sheet)
- IT/digital: [NTT DATA](https://applink.onecareer.jp/companies/37/selection_summaries), [Fujitsu](https://applink.onecareer.jp/companies/138/selection_summaries), [NEC](https://www.onecareer.jp/companies/139/experiences/2027/402), [Hitachi](https://www.onecareer.jp/companies/36/experiences/2027/126/1326442)
- Pharma/consumer R&D: [Kyowa Kirin](https://www.onecareer.jp/companies/4315/experiences/2025/9911/961321), [Kobayashi Pharmaceutical](https://syukatsu-kaigi.jp/companies/41883/experiences/entry_sheet?content=screening)

Observed cross-company patterns are stored in `corpus-findings.md` and `role-playbooks.md`, not copied from individual candidate answers.

## Research worksheet

For each company and role, record:

| Field | Required content |
|---|---|
| Company and date | canonical name, research date |
| Exact role/course | wording from official recruitment source |
| Work object | product, process, system, data, user, or customer |
| Technical problem | supported constraint or development question |
| Applicant evidence | direct, adjacent, or developmental fit |
| Company distinction | evidence that fails the competitor-replacement test |
| Historical prompts | year, role, prompt, limit, source |
| Review hypothesis | recurring employee-report theme, clearly labelled subjective |
| Verification gap | what must still be checked before submission |

## Copyright and access boundary

- Never bypass login, CAPTCHA, robots restrictions, paywalls, or rate limits.
- Use authorized browser access only when the user controls the account.
- Store summaries and source links, not complete third-party ES answers.
- Quote minimally and only when exact wording is needed.
- Preserve graduation year and role so old prompts are not presented as current.

# Completed-Application Corpus Findings

This reference summarizes structural observations from the user-authorized `finished` folder. It must not reproduce personal answer text. Re-run the source analysis when the folder materially changes.

## Corpus snapshot

- Research date: 2026-08-25
- Files inspected: 72 total
- Markdown files: 70, of which 65 were non-empty
- Other files: one DOCX and one PDF
- Explicit character-limit mentions found in Markdown: 343
- Most frequent limits: 400 characters (76 mentions), 300 (63), 200 (59), 100 (39), and 50 (27)

The corpus is not a statistically representative sample of all Japanese recruiting. It is highly relevant to this applicant because it reflects the companies and technical courses actually considered.

## Repeated prompt families

### Research explanation

Common variants ask for a theme, purpose, social or industrial significance, method, current progress, originality, difficulty, or an explanation understandable to non-specialists.

Answer according to the verb in the prompt:

- `概要・内容`: explain the object, purpose, method, and current finding.
- `工夫・独創性`: spend most space on the applicant's decision and why the standard approach was insufficient.
- `困難・行き詰まり`: show diagnosis, changed hypothesis or method, verification, and learning.
- `専門外にも`: translate the technical noun, not the scientific logic. Retain cause and effect.
- `業務でどう活かす`: identify a transferable mechanism, not only a transferable tool.

### Course or theme choice

Many technical internships ask why a particular course, department, or practice theme was selected. This is narrower than an ordinary company motivation.

Use:

```text
theme-specific problem -> relevant prior evidence -> what must be learned in that setting -> next action or contribution
```

Naming only the company or broad industry does not answer a theme-choice prompt.

### Technical contribution

Prompts often combine a desired role with `どう貢献するか`, `活かせること`, or `実現したいこと`.

Separate:

1. What the applicant can do now.
2. What must be learned after joining.
3. What technical or customer outcome becomes possible.

Avoid jumping directly from academic research to a large social claim.

### Challenge, failure, and teamwork

Technical employers frequently test work process indirectly. Useful evidence includes:

- how the applicant defined the problem;
- how competing causes were separated;
- what was prioritized under time or resource constraints;
- how data, experiments, users, or teammates changed the decision;
- how reproducibility or handoff was secured.

Do not turn every teamwork answer into leadership. A sound technical contribution may be specification alignment, experiment design, review, documentation, or integration.

## Character allocation

These are starting ratios, not mandatory templates.

| Limit | Recommended emphasis |
|---|---|
| 50–100 | direct answer + one differentiating noun or action |
| 150–200 | answer 20%, evidence 50%, role/theme link 30% |
| 250–300 | answer 15%, context 15%, judgment/action 40%, result and transfer 30% |
| 400 | answer 10%, problem 15%, judgment/action 40%, evidence 20%, transfer 15% |
| 500–800 | add alternatives considered, verification, limitations, and future work; do not merely add background |

When several short fields are connected, allocate evidence across the entire form. Do not repeat the same research description in every answer.

## Cross-answer consistency

Before finalizing a multi-question ES, check:

- the desired role is the same across motivation, course choice, and future plan;
- the claimed strength is visible in the research or project episode;
- technical depth does not contradict the self-declared experience level;
- internship learning goals are not written as if the applicant already masters the work;
- the contribution is plausible for a new graduate;
- numbers, awards, publications, tools, and project outcomes can be defended in an interview.

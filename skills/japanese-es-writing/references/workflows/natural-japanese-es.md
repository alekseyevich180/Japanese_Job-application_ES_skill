# Natural Japanese for Entry Sheets

This guide is the ES-specific adaptation layer for the complete vendored `natural-japanese` snapshot under the skill root's `vendor/natural-japanese/`. It does not replace the upstream writing constitution, diagnostic formula, readability catalog, or inspection scripts. ES content rules remain authoritative: preserve facts, answer the prompt, fit the company and role, and obey the form's character-count convention.

Use the parent `SKILL.md` for mode selection and command paths. Load upstream references progressively from `vendor/natural-japanese/references/` when their corresponding findings or review modes require them.

## 1. Design Before Drafting

Write down three items before producing prose:

1. The answer's main claim in one sentence, narrowed to 1–2 company-aligned selling points (do subtraction; recruiters scan ES in seconds).
2. The episode, action, or verified company fact that proves it.
3. What the reader should understand about the applicant's fit after reading.

For `志望動機`, keep **the company** at the center: anchor in a specific business unit, product or process, verified role pain point, and post-joining work, keeping personal research to at most one granularity-matched sentence (or omitting it). If an answer still consists mainly of enthusiasm, values, or personality labels, the problem is missing evidence rather than wording.

Use emphasis unevenly. Spend characters on the applicant's choice and action; compress routine background. A perfectly symmetric sequence of situation, task, action, result, and learning often sounds assembled. STAR is an evidence checklist, not a five-sentence template.

## 2. Drafting Constraints

- Put the answer to the prompt in the first one or two sentences. Research answers state the purpose first. Follow `../es/openings-and-endings.md` for the first and last sentences and `../es/revision-rules.md` for the default grammar and register rules.
- Prefer concrete subjects and verbs: 「私は進捗表を作成した」 is clearer than 「進捗管理の改善が行われた」.
- Keep the subject and predicate close enough to identify on first reading.
- Give each sentence one main job, but do not split fluent Japanese merely to make sentences uniformly short.
- Use numbers, frequency, scale, role, and before/after change only when supplied or verifiable.
- Explain technical work by function or purpose before dense terminology when the first reader is a general recruiter.
- Vary sentence length and endings only where the content supports it. Forced variety is another kind of artificial writing.
- Preserve an applicant's own vocabulary when it is understandable and appropriate. Naturalness does not mean replacing every plain word with a formal synonym.

## 3. Chinese-to-Japanese Conversion

Translate the intended relation between facts, not the Chinese surface order.

Check especially for:

- A long introductory background delaying the answer.
- Repeated 「私は」 where Japanese can keep the subject implicit.
- Abstract nouns replacing actions, such as 「能力の向上」「理解の深化」「改善の実現」.
- Strong self-evaluation without evidence, such as 「優れた」「大きな」「非常に高い」.
- Direct renderings such as 「〜することができる」「〜という点で」「〜することによって」「〜を持っている」 when a direct verb is clearer.
- Causal links added only because the source uses 「因此」「通过」「从而」. Keep the link only if the evidence truly supports it.

Do not erase culturally or personally meaningful detail. Reorder and explain it for the recruiter instead.

## 4. AI-like Patterns to Inspect

These are suspicions, not forbidden words. Revise only when the expression is vague, repetitive, or unsupported in context.

- Generic enthusiasm: 「深く共感しました」「非常に魅力を感じています」.
- Empty learning: 「多くのことを学びました」「貴重な経験となりました」.
- AI-sounding words: 「不可欠」「多角的」「非常に重要」「培う」.
- Inflated conclusions: 「大きく貢献できると確信しています」.
- Claims stronger than the facts: 「確立した」「独創性を発揮した」「誰でも再現できる」.
- Repeated contrast: 「単に〜ではなく、〜」「〜だけでなく、〜も」.
- Repeated molds: every paragraph uses claim → reason → future, or three consecutive sentences begin with the same phrase.
- Nominalized bullet-like prose: 「課題の特定。施策の実施。成果の創出。」.
- Predictable endings: several consecutive sentences end in 「〜ました」 or 「〜と考えています」 without a natural reason.
- Decorative business vocabulary that does not add evidence: 「価値創出」「シナジー」「成長環境」「グローバルな舞台」.

Prefer a specific action, reason, or object over a more impressive synonym. For example, replace 「改善を実現しました」 with what changed and how: 「担当を二つに分け、確認時間を週30分短縮しました」, but only if those facts are true.

## 5. Readability Review

Read each sentence once without backtracking and inspect:

- Can the subject and predicate be paired immediately?
- Does a long modifier make the reader wait too long for the noun?
- Does 「これ／それ／その経験」 have one clear referent?
- Does the punctuation show the intended dependency, or merely break the sentence at fixed intervals?
- Are two different claims joined by 「が」「ので」「ため」 and better separated?
- Does the paragraph's first sentence state its role in the answer?

Shorter is not always clearer. Preserve the causal relation and the applicant's decision even if a clean revision uses slightly more characters; compress lower-value background instead.

## 6. Inspection and Convergence

For a saved draft, run both the upstream Natural Japanese lint and the ES-specific supplement as directed by the parent `SKILL.md`. The ES-specific command is:

```text
python skills/japanese-es-writing/scripts/quality/es_lint.py draft.md --json
```

If the platform gives a limit, add `--limit N`. The script reports both raw characters and characters excluding whitespace because application forms differ. Confirm the target form's rule rather than assuming one count.

The script treats each Japanese paragraph as one answer and skips prompt headers and Chinese notes, so a whole company file can be checked at once; cross-answer findings such as `repeated_closing` need several answers in one file. Add `--single-answer` when one answer spans several paragraphs, and `--allow NAME,NAME` for company, product, or software names that should not be reported as abbreviations. `../es/revision-rules.md` maps each rule to its category.

For each finding, decide one of:

- Revise: the wording is genuinely vague, repetitive, translated, or hard to parse.
- Keep: the wording is accurate and natural in this context; note the reason mentally or in temporary working notes.

After revision, rerun the check once. Stop when no new material problem appears and a final aloud-reading pass is smooth. Do not chase zero findings: the script identifies review targets, not errors, and a zero-score objective can erase voice or facts.

## 7. Final ES Checklist

- The opening answers the exact prompt.
- Subtraction was applied (1–2 company-aligned selling points, no kitchen-sink listing).
- For 志望動機, the body stays company-centered (specific BU/product/process, verified role pain point when available, at most one granularity-matched sentence on personal research if any, and a collaborative closing).
- The strongest evidence receives the most space.
- Actions distinguish the applicant from the team as a whole.
- Results do not exceed the supplied facts, and no review sites (OpenWork/口コミ) are cited.
- Company-specific language could not be pasted unchanged into a competitor's ES.
- Episodes, target business unit, and selling points are consistent with any prior ES or interview script for the same company.
- Abstract strengths are demonstrated by behavior.
- No phrase exists only to sound formal, enthusiastic, or comprehensive.
- Repeated subjects, endings, and sentence molds have been reviewed in context.
- Character count uses the target form's convention.
- The final text sounds plausible when spoken by this applicant in an interview.

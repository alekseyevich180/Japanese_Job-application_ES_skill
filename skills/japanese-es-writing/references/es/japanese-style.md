# Japanese Style

## Tone

Default to polite written Japanese. Use です・ます for most ES unless the user asks for だ・である.

Good ES prose is:

- Clear
- Specific
- Calm
- Evidence-based
- Forward-looking

Avoid:

- Excessive humility: 「未熟ではありますが」repeated too often.
- Excessive confidence: 「必ず大きく貢献できます」without evidence.
- Translationese: 「私はこの経験から多くのことを学びました」without naming the learning.
- Generic enthusiasm: 「非常に魅力を感じました」「深く共感しました」without a reason.

## Avoid Mechanical Replacements

Do not replace words from a fixed synonym table. Choose a verb that names the actual action or change. For example:

```text
とても興味があります -> [何を、なぜ志望するのか]を述べる
勉強しました -> [調査した／実験した／設計した／検証した]など実際の行動を書く
頑張りました -> [どの課題に、どう働きかけたか]を書く
いい経験になりました -> [判断や行動がどう変わったか]を書く
コミュニケーション能力 -> 相手の状況を踏まえて調整する力
リーダーシップ -> 周囲を巻き込みながら前に進める力
```

## Sentence Control

Keep one sentence to one main point. Clause count is a warning sign, not a mechanical rule: split a sentence when the subject-predicate relation or logical connection becomes hard to follow.

Prefer:

```text
当初は、メンバー間で作業の進め方に差があり、進捗が遅れていました。そこで私は、各自の担当範囲と期限を整理し、週に一度進捗を共有する場を設けました。
```

Avoid:

```text
メンバー間で作業の進め方に差があって進捗が遅れていたので、私は各自の担当範囲と期限を整理して週に一度進捗を共有する場を設けることで改善しました。
```

## Final Check

Check for:

- Same phrase repeated too often.
- First-person overuse: 「私は」at the beginning of every sentence.
- Unsupported claims.
- Company name and industry accuracy.
- Word or character limit.
- Repeated endings, sentence openings, or claim-evidence-result molds.
- Translationese such as unnecessary 「〜することができる」「〜という点で」「〜することによって」.
- Long strings of modifiers before the noun and unclear demonstratives such as 「これ」「その」.

For the ES adaptation, read `../workflows/natural-japanese-es.md`. For detailed generation constraints, translationese categories, readability principles, and revision decisions, follow `../workflows/naturalness-and-diagnosis.md` and the parent `SKILL.md`.

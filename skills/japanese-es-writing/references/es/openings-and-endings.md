# Openings and Endings

These patterns come from a professional ES tutor's revisions of about 330 answers written by a Chinese-speaking doctoral applicant (2026-05 to 2026-12). The tutor changed openings and endings more often than any other part. Use them as defaults, not as fixed templates: the prompt and the facts decide the final wording. The other default rules from the same revisions are in `revision-rules.md`.

## Openings

The first sentence answers the prompt directly. It repeats the prompt's key noun (強み, 研究, 力を入れたこと, 志望理由), then gives the answer. It does not restate the prompt in grander words. For example, it uses 「工夫したのは」, not 「独創性を発揮した点は」.

| Prompt type | Default first sentence |
| --- | --- |
| 自己PR | 私の強みは、[具体的な力]です。 |
| 強みが表れた経験 | 私の強みが表れたのは、[時期・場面]で[行動]した経験です。 |
| 長所・短所 | 私の長所は、[具体的な力]点です。一方で短所は、[具体的な傾向]ことです。 |
| 研究概要 | 私の研究は、[目的]に向け、[対象]で[現象]が起きる理由を明らかにすることです。／博士課程では、[目的]に向け、[テーマ]を研究しています。 |
| 研究の工夫 | 研究の中で工夫したのは、[手段]を[自作・導入]したことです。 |
| ガクチカ | 学生時代に最も力を入れたのは、[活動]で[目標]に取り組んだことです。 |
| 挫折・困難 | [時期]の[活動]で、[困難の内容]ことです。／[時期]の[活動]で、[困難]を経験しました。 |
| 志望動機 | 私は、貴社の[具体的な事業部・製品・工程]で[課題・取り組み]に携わりたいと考え、志望します。／[具体的な事業・工程]に取り組む貴社で、[職種]として[やりたいこと]に挑戦したく、志望します。 |
| インターン志望 | 貴社のインターンシップを志望したのは、[学びたいこと]を[現場で]学びたいからです。／[学びたいこと]を学びたいと考え、本実習を志望します。 |
| 希望コース・テーマ | 第1希望として[コース名]を志望します。／[理由]と考え、第1希望としました。 |
| 入社後にやりたいこと | 入社後は[職種]として、特に[工程・テーマ]に取り組みたいです。 |
| 大切にしている価値観 | 私が大切にしているのは、[行動の原則]ことです。 |
| 経歴・学歴 | [大学]で[専攻]を学んだ後、…（「私は」なしで始めてよい） |
| 短い設問（約200字以下） | 設問を繰り返さず、答えから始める：「[理由]からです。」「[成果]ことです。」 |

Rules:

- Research answers put the purpose (what the research is for, where it will be used) in the first sentence. Do not open with the observed phenomenon alone, for example 「〜のうち一方は酸化され…」.
- For 志望動機, anchor the opening in the company's specific business unit, product, or process rather than a long self-introduction. Keep personal research to at most one concise sentence (or omit it), leaving research detail for 研究概要 and interviews.
- Use 「私は」 at most once, in the first sentence. Do not start later sentences with it. `es_lint` reports `first_person_count` and `first_person_position` when this is broken.
- Indirect questions in the opening become nouns. Write 「異なる反応性を示す理由を明らかにする」, not 「なぜ異なる反応性を示すのかを明らかにする」.
- Answers that list items (経歴, 部活, 資格) become full sentences, not 「項目：内容」 notes.
- If the form or the other answers use だ・である調, keep it through the whole answer. The tutor converted whole answers, not single sentences.

## Endings

The last one or two sentences give one of the endings below, chosen by prompt type. They must not summarize the body (natural-japanese rule: 結びで要約を繰り返さない).

### A. Concrete learning (経験・自己PR・ガクチカ・困難)

```text
この経験から、[具体的な行動・判断の仕方]ことの大切さを学びました。
この経験を通じて、[具体的な行動]力を身につけました。
```

The learning names a behavior that the episode showed, for example:

- 「結果が出ないときほど原因を分けて考え、検証を重ねること」
- 「相手の状況を見ながら役割や進め方を調整すること」
- 「専門の異なる相手の仕事も理解し、自分の前提を疑いながら検証すること」

Never write 「多くのことを学びました」 or 「貴重な経験となりました」.

### B. Company link (any prompt when space allows; required for 志望動機)

```text
入社後は[職種]として[具体的な工程・課題]に向き合い、[部署・現場]の皆様と共に[実現したい価値・目標]に取り組みたいです。
貴社でも、[具体的な工程・製品・職種の場面]で[強み]を生かし、関係部署の皆様と共に[貢献内容]を実現したいです。
この力は、[会社の具体的な課題]にも生かせると考えています。
```

The company part names a specific business unit, process, product, customer problem, or role of this company—never 「貴社の発展」 or 「社会に貢献」 alone. For 志望動機, prefer the pattern `入社後にやりたいこと → 誰と共に` (e.g., 「〜の皆様と共に〜したいです」) to convey understanding of the company and a positive attitude toward working together.

### C. Research outlook (研究概要)

```text
今後は[次の解析・実験]を進め、[応用先]の設計指針につなげたいと考えています。
[最終目的]を明らかにすることを目指しています。
```

### D. Internship purpose

```text
[具体的な対象]をどのように[設計・検証・量産]しているのかを学びたいです。
そのうえで、[自分の経験]が[開発のどの段階]で役立つかを確かめたいです。
```

### E. Career plan (入社後・キャリア)

```text
将来は[担当工程・専門]を深め、[任されたい役割]を担える技術者を目指します。
```

### F. Values and weaknesses (価値観・短所)

A habit the applicant still keeps may use 「〜ています」. Name the habit, not an attitude.

```text
この経験から、[原則]を判断の軸にしています。
[短所への対処]よう心がけています。
```

### Choosing and varying

- If the limit leaves room for only one ending, experience prompts keep A and company prompts keep B.
- Across one company's ES, vary the closing verbs: 学びました, 身につけました, 生かしたいです, 確かめたいです. Do not end every answer with 「〜の大切さを学びました」. When one file holds several answers, `es_lint` reports `repeated_closing` if two answers end with the same verb.
- Do not start the closing sentence of several answers with the same phrase (「この経験から」「その結果」). `es_lint` reports `repeated_closing_opening` and `repeated_connective`.
- Use 「〜することができました」 at most once per answer, for a result that took effort. The modest tone fits ES, but repeating it makes the answer wordy. `es_lint` reports `can_overuse`.
- Use 「AだけでなくB」 or 「AではなくB」 at most once per answer. `es_lint` reports `contrast_overuse`.

## Before and After (anonymized)

```text
Before: 独創性を発揮した点は、表面の計算モデルを自動で作るライブラリを自作したことです。
After:  研究の中で工夫したのは、材料表面の計算モデルを自動生成するライブラリを自作したことです。

Before: [現象の説明]を研究しています。…この経験から、複雑な課題も要素に分けて検証を重ねれば解決できると学びました。
After:  [応用目的]に向け、[現象]を研究しています。…この経験を通じ、結果が出ないときほど原因を分けて考え、検証を重ねることの大切さを学びました。

Before: 私は研究経験を活かし、高い技術力で業界をリードする貴社の発展に貢献したいと考え志望しました。
After:  私は、貴社の[事業部]が手掛ける[製品・工程]で[具体的な課題]に向き合いたいと考え、志望します。…入社後は[職種]として[具体的な工程]の条件最適化に携わり、製造・開発の皆様と共に歩留まり向上を実現したいです。
```

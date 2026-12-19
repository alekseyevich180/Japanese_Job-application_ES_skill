# ES Revision Rules

These default rules come from professional ES tutor revisions for Chinese-speaking applicants. Apply them whenever you write or revise an ES answer. Openings and endings by prompt type are in `openings-and-endings.md`.

The rules are defaults, not a replacement table. Apply each one where it fits the sentence, and keep facts, necessary terms and the applicant's voice. The last column of each table names the `es_lint` category that flags the case for review; a dash means the rule needs human judgment.

## Content

| Rule | Example | `es_lint` |
| --- | --- | --- |
| Separate listed items with 「、」, not 「・」. Use 「や」 when the list is not complete. Keep a 「・」 that is part of a company or job name, such as 技術販促・応用研究. | 材料、プロセス、評価 | `nakaguro_list` |
| Write the full name first for abbreviations of materials, element symbols and reactions. Common instrument and process abbreviations such as SEM, XPS and ALD may stay as they are. | 二酸化ケイ素（SiO2）、窒化ガリウム（GaN）、酸素還元反応（ORR） | `abbreviation_first_use` |
| In research prompts, the first sentence states the purpose: what the research solves and where it will be used. The phenomenon, method and result come after it. | see `openings-and-endings.md` | – |
| The last one or two sentences do not repeat the body. Experience prompts end with a concrete way of working that was learned, never 「多くのことを学びました」. Company prompts end with a link to a specific process, product or role of that company. When characters run short, experience prompts keep the learning and company prompts keep the link. | see `openings-and-endings.md` | `empty_learning` |
| Compress lists of instruments or process steps into one sentence, and spend the characters on the applicant's own judgment and action. | SEM、TEM、XRD、XPSなどで形状や表面状態を調べました。 | – |
| Do not claim more than the facts. Replace 「確立した」「独創性を発揮した」「誰でも再現できる」 with what actually happened. | 見直した、工夫した、同じ条件から再生成できる | `overclaim` |
| Keep 志望動機 centered on the company's specific business unit, product/process, verified role pain point, and post-joining work. Keep personal research to at most one concise sentence (or omit), and close with a collaborative attitude (「〜の皆様と共に〜したいです」). | see `frameworks.md`, `openings-and-endings.md` | – |
| Do subtraction (1–2 company-aligned selling points only) and align granularity: anchor the company side to a concrete business unit/process (never 「技術力が高い」「業界をリードする」) and match any self-link to a specific stage (never 「研究経験を活かしたい」). | 具体的な工程・業務での原因切り分けに生かす | `generic_company_praise`, `vague_transfer` |
| Never cite OpenWork or口コミ sites in an ES, and never fabricate role pain points or unverified internal details. | | `review_site_citation` |
| Keep episodes, target business unit, and selling points consistent with any previously submitted ES or interview script for the same company. | | – |

## Grammar

| Rule | Example | `es_lint` |
| --- | --- | --- |
| Use the past tense for finished experiences. Do not describe past events with 「〜ようにしています」「〜と感じています」「〜ことが多くあります」. Keep 「〜ています」 for research and habits that still continue. | 〜ようにしました、〜と感じました、〜ことがありました | `tense_check` |
| List everything with 「、」 or 「と」. List only some examples with 「や」「など」. | | – |
| Use 「〜につなげる」「〜に活かす」, not 「〜へつなげる」「〜へ活かす」. Use 「も」 for an addition. | 整合性も確認しました | `particle_ni` |
| In written connections, use the continuative form instead of chaining 「〜て、〜て、」. | 〜を用い、〜し、 | `te_chain` |
| Turn indirect questions into nouns. | なぜ〜のかを明らかにする → 〜理由を明らかにする | `indirect_question` |
| Do not put a comma after a short subject or a short adverbial. Split a sentence of about 85 characters or more into two at a 「、」. | 私は研究で数値解析を… | `comma_after_short_subject`, `long_sentence` |

## Register

| Rule | Example | `es_lint` |
| --- | --- | --- |
| Prefer written, formal wording, but do not stack kanji compounds. | 見分ける → 識別する、理由 → 要因、見つける → 見いだす、での → における | `register_check` |
| Do not use collocations translated from Chinese. Chinese terms such as 落地, 调控 and 良率 never appear in Japanese prose. | 計算コストが大きい → 計算時間がかかる | `chinese_collocation` |
| Delete emphasis and filler. Use 「自ら」 only to separate what the applicant did from what others did. Delete 「これまで、」「特に」「強く」「また、」 when the sentence works without them. | | `filler_word` |
| Use 「私は」 at most once per answer, in the first sentence. | | `first_person_count`, `first_person_position` |

## Naturalness

| Rule | Example | `es_lint` |
| --- | --- | --- |
| Do not use AI-sounding words or empty verbs. Replace them with the concrete action or object. | 不可欠、多角的、非常に重要、極めて重要、培う、言語化する、深掘りする、〜していきたいと思います | `ai_vocabulary` |
| Avoid inanimate-subject metaphors, essay-style hedging closers, and stiff template phrasing; keep the actor (`動作主`) and concrete action clear. | 浮き彫りにした、可能にしました、もたらした、〜と言えるでしょう、〜と認識しています、〜に他なりません | `inanimate_metaphor`, `ai_hedging_closer`, `stiff_translationese` |
| Use 「〜することができました」 at most once per answer, and only for a result that took effort. | | `translationese_can`, `can_overuse` |
| Use 「AだけでなくB」 or 「AではなくB」 at most once per answer. | | `contrast_mold`, `contrast_overuse` |
| Across the answers for one company, vary the closing verbs. Do not end every answer with 「〜の大切さを学びました」. Do not start sentences with the same word again and again (「そこで」「その結果」「この経験から」). | 学びました／身につけました／生かしたいです／確かめたいです | `repeated_closing`, `repeated_closing_opening`, `repeated_connective`, `consecutive_opening` |

## Using the Lint

`es_lint` treats each blank-line-separated Japanese paragraph as one answer, reporting both total counts and per-answer character counts (`answers` in `--json`) so per-answer counts (「私は」, 「することができました」, contrast, `--limit`) and cross-answer checks (closing verbs, closing openings) work on a whole company file. Pass `--single-answer` when one answer spans several paragraphs. Pass `--allow` with company, product or software names that `abbreviation_first_use` should skip.

Every finding is a review target. Keep the wording when it is accurate and natural in context: a 「・」 inside a company name, a 「私は、」 that marks the subject of a long sentence, or a 「特に」 that singles out one item from a list.

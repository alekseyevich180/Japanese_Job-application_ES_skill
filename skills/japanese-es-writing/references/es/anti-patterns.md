# ES Anti-Patterns (Before / After & False-Positive Guards)

Use this catalog during drafting and final self-audit. Each entry names a recurring failure mode in Japanese Entry Sheets written by Chinese-speaking applicants, along with exact trigger phrases, why recruiters discount it, when to **keep** it (false-positive guard), and a concrete rewrite.

---

## 1. Interchangeable Company Praise (`どの企業にも当てはまる志望理由`)

- **Words to watch**: `高い技術力`, `技術力が高い`, `業界をリードする`, `最先端の技術`, `貴社の発展に貢献`, `グローバルな舞台`, `成長環境`
- **Problem**: Fails the Competitor-Swap Test—blank out the company name and the sentence fits any top-5 rival.
- **False-positive guard**: Keep a term like `最先端` only when immediately anchored to a verified node, product line, or process (e.g., `2nm世代向けEUVマスク検査装置`).
- **Before**:
  > 高い技術力で業界をリードする貴社の最先端技術に魅力を感じ、貴社の発展に貢献したいと考え志望しました。
- **After**:
  > 貴社の半導体製造装置事業が手掛ける成膜工程の均一性向上に携わりたいと考え、志望します。

---

## 2. Research-Heavy 志望動機 & Granularity Mismatch (`研究偏重・粒度の不一致`)

- **Words to watch**: `研究経験を活かしたい`, `研究で学んだことを活かしたい`, multi-sentence research explanations inside `志望動機`
- **Problem**: Turns `志望動機` into a second `研究概要`, leaving no room for the company's business, role pain points, or post-joining work; or pairs a specific company process with a vague self-claim.
- **False-positive guard**: Detailed research explanations belong in `研究概要` and interviews, not `志望動機`.
- **Before**:
  > 私は大学院で酸化物薄膜の反応機構を研究し、第一原理計算と分光測定で反応経路を解析しました。この研究経験を活かし、貴社でも貢献したいです。
- **After**:
  > 貴社の中期経営計画で注力する車載向けパワー半導体の信頼性評価工程に携わりたいと考え、志望します。一方、現場では顧客要求に応じた信頼性確保と量産コストの両立が課題になると認識しています。実験と計算を照合して要因を切り分けてきた経験は、不良原因の初期特定に生かせると考えています。

---

## 3. Kitchen-Sink Listing (`引き算の欠如`)

- **Words to watch**: listing 3–4 unrelated strengths (`分析力・実行力・コミュニケーション力・語学力`) or multiple episodes in a single 400-character answer.
- **Problem**: Recruiters scan ES in seconds. Packing everything blurs the applicant's positioning and leaves zero space for concrete actions.
- **False-positive guard**: Keep two complementary traits only when one single episode directly proves both.
- **Before**:
  > 私の強みは分析力と行動力、さらに周囲を巻き込む調整力と語学力です。研究、アルバイト、留学のすべてでこれらを発揮しました。
- **After**:
  > 私の強みは、原因を要素ごとに切り分けて検証を重ねる力です。研究室の測定再現性が低下した際、手順を工程別に点検し、温度管理のばらつきを特定しました。

---

## 4. Overclaiming & Inflated Certainty (`確信度の水増し`)

- **Words to watch**: `確立した`, `独創性を発揮した`, `誰でも再現できる`, `必ず大きく貢献できる`, `確信しています`, `革新する`
- **Problem**: Claims more than a student or researcher can prove; triggers skeptical interrogation in interviews.
- **False-positive guard**: Keep `確立した` only when a verified standard protocol or published/adopted framework was genuinely created by the applicant.
- **Before**:
  > 独創性を発揮して新たな解析手法を確立し、誰でも再現できるようにしました。入社後も必ず大きく貢献できると確信しています。
- **After**:
  > 研究の中で工夫したのは、条件設定を共通化し、同じ手順で再生成できる解析スクリプトを自作した点です。入社後は現場の皆様と共に評価手順の標準化に取り組みたいです。

---

## 5. Empty Learning & Summary Closers (`空虚な学び・本文の言い換え結び`)

- **Words to watch**: `多くのことを学びました`, `貴重な経験となりました`, `〜の重要性を実感しました` (without naming the concrete behavior)
- **Problem**: Wastes the final 1–2 sentences—the highest-recall position in an ES—on generic reflection or a summary of what the reader just read.
- **False-positive guard**: Short answers (<200 chars) may drop the closing reflection entirely when space allows only the direct answer and evidence.
- **Before**:
  > この経験から、チームで協力することの大切さなど多くのことを学びました。大変貴重な経験となりました。
- **After**:
  > この経験から、進捗が滞ったときほど認識のずれを言語化し、各自の担当と期限を再整理する行動を身につけました。

---

## 6. Inanimate-Subject Metaphors & Translationese (`翻訳調・無生物主語`)

- **Words to watch**: `〜することができる` (repeated), `〜という観点から`, `〜することによって`, `〜を持っている` (`能力を持っている`), `〜が〜を可能にしました`, `浮き彫りにした`
- **Problem**: Reads like machine-translated Chinese/English prose; obscures who actually took the action (`動作主`).
- **False-positive guard**: Keep one `〜することができました` per answer when expressing modest accomplishment after genuine effort.
- **Before**:
  > 条件を見直すことによって、誤差を低減することができました。この結果は、温度管理の重要性を浮き彫りにし、安定した評価を可能にしました。
- **After**:
  > 測定条件を見直し、誤差を半減させました。温度管理のばらつきが主因だと分かり、以降の評価条件を安定させました。

---

## 7. Chinese Collocation & Term Leakage (`中国語直訳・用語混入`)

- **Words to watch**: `計算コストが大きい`, `良率`, `制程`, `光刻`, `刻蚀`, `晶圆`, `调控`, `落地`
- **Problem**: Immediately breaks native readability and signals unedited translation from Chinese notes.
- **False-positive guard**: None for Chinese simplified terms—always replace with native Japanese terms (`歩留まり`, `工程`, `リソグラフィ`, `エッチング`, `ウエハー`, `制御`, `現場への導入`, `計算時間がかかる`).
- **Before**:
  > 従来の計算手法は計算コストが大きく、量産現場への落地や良率改善につながらない課題がありました。
- **After**:
  > 従来の手法は計算時間がかかり、量産現場への導入や歩留まり改善につなげにくい課題がありました。

---

## 8. Subject-Predicate Drift & Long Clauses (`一文長・〜て連鎖・間接疑問`)

- **Words to watch**: sentences ≥85 characters, `〜て、〜て、`, `なぜ〜のかを明らかにする`, commas right after short subjects (`私は、`)
- **Problem**: Forces the reader to backtrack to pair the subject with its verb, failing the 5-second scan test.
- **False-positive guard**: Keep `私は、` if a long modifying clause follows and the comma genuinely prevents misparsing.
- **Before**:
  > 私は、なぜ膜厚が不均一になるのかを明らかにするため、条件を変更して、測定を繰り返して、データを比較して、ガス流量の影響が大きいことを突き止めました。
- **After**:
  > 私は膜厚が不均一になる要因を明らかにするため、成膜条件を変更しながら測定を重ねました。条件ごとのデータを比較し、ガス流量の偏りが主因であると特定しました。

---

## 9. AI Vocabulary & Contrast Molds (`AI語彙・対比構文の反復`)

- **Words to watch**: `不可欠`, `多角的`, `非常に重要`, `培う`, `価値創出`, `シナジー`, repeated `AだけでなくB` / `AではなくB`
- **Problem**: Classic LLM fingerprints that replace concrete engineering or workplace actions with abstract varnish.
- **False-positive guard**: Keep at most one `AだけでなくB` or `AではなくB` per answer when correcting a real contrast or misconception.
- **Before**:
  > 研究で培った多角的な視点は、品質改善に不可欠であり、非常に重要だと考えています。単なる分析だけでなく、価値創出につなげたいです。
- **After**:
  > 実験データと計算結果を照合して原因を切り分ける手順は、工程異常の調査に直結します。原因特定にとどまらず、再発防止の条件提案まで担いたいです。

---

## 10. Tense Drift, `私は` Repetition & Review-Site Citations (`時制・主語反復・口コミ引用`)

- **Words to watch**: `〜ようにしています` / `〜と感じています` / `〜ことが多くあります` for finished episodes; multiple `私は` or `私は` outside sentence 1; `OpenWork`, `口コミ`, `就活会議`, `ワンキャリア`
- **Problem**: Present-progressive tense blurs finished past actions with ongoing habits; repeated `私は` feels translated; citing review sites violates sourcing boundaries and hurts credibility.
- **False-positive guard**: Keep `〜ています` for currently ongoing research or active daily habits (e.g., `現在も〜を心がけています`).
- **Before**:
  > 私はゼミで進行管理を担当しました。私は毎回事前に論点を共有するようにしています。OpenWorkの口コミでも調整力が重要と書かれていたため、貴社でも生かしたいです。
- **After**:
  > 私はゼミで進行管理を担当し、毎回事前に論点を共有するようにしました。関係部署間の調整が欠かせない貴社の開発現場でも、認識を揃えて議論を進める力を生かしたいです。

---

## Two-Pass Self-Audit (Run Before Final Output)

1. **Pass 1 — Recruiter & Logic Audit**:
   - Can an HR reader grasp the claim and 1–2 selling points in 5 seconds?
   - Does `志望動機` survive the Competitor-Swap Test and stay company-centered?
   - Does every claim stay strictly within supplied or officially verified facts?
2. **Pass 2 — Voice & Anti-Pattern Audit**:
   - Ask explicitly: *"What still sounds like AI boilerplate, Chinese translationese, or overclaimed jargon?"*
   - Read aloud once: vary closing verbs across answers for the same company (`学びました` / `身につけました` / `生かしたいです` / `確かめたいです`) and confirm the applicant could actually speak these sentences naturally in an interview.

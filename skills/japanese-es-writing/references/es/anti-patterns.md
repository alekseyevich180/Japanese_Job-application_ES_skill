# ES Anti-Patterns (Before / After & False-Positive Guards)

Use this catalog during drafting and final review. Each entry names a common failure mode in Japanese Entry Sheets written by Chinese-speaking applicants, along with trigger phrases, why recruiters discount it, when to keep it (false-positive guard), and a concrete rewrite.

---

## 1. Interchangeable Company Praise (`どの企業にも当てはまる志望理由`)

- **Words to watch**: `高い技術力`, `技術力が高い`, `業界をリードする`, `最先端の技術`, `貴社の発展に貢献`, `グローバルな舞台`, `成長環境`
- **Problem**: Fails the Competitor-Swap Test. Blank out the company name and the sentence fits any top-5 rival.
- **False-positive guard**: Keep `最先端` only when tied directly to a verified node, product line, or process (e.g., `2nm世代向けEUVマスク検査装置`).
- **Before**:
  > 高い技術力で業界をリードする貴社の最先端技術に魅力を感じ、貴社の発展に貢献したいと考え志望しました。
- **After**:
  > 貴社の半導体製造装置事業が手掛ける成膜工程の均一性向上に携わりたく、志望します。

---

## 2. Research-Heavy 志望動機 and Granularity Mismatch (`研究偏重・粒度の不一致`)

- **Words to watch**: `研究経験を活かしたい`, `研究で学んだことを活かしたい`, multi-sentence research explanations inside `志望動機`
- **Problem**: Turns `志望動機` into a second `研究概要`, leaving little space for the company's business, role pain points, or post-joining work, or pairs a specific company process with a vague self-claim.
- **False-positive guard**: Keep technical depth for `研究概要` and interviews, not `志望動機`.
- **Before**:
  > 私は大学院で酸化物薄膜の反応機構を研究し、第一原理計算と分光測定で反応経路を解析しました。この研究経験を活かし、貴社でも貢献したいです。
- **After**:
  > 貴社の中期経営計画で強化する車載向けパワー半導体の信頼性評価に携わりたく、志望します。車載用途では厳しい信頼性基準を満たしつつ量産コストも抑える必要があり、評価条件の決め方が難しいと聞きました。実験と計算を照合して要因を切り分けてきた経験は、不良原因の初期特定に役立つはずです。

---

## 3. Kitchen-Sink Listing (`引き算の欠如`)

- **Words to watch**: listing 3–4 unrelated strengths (`分析力・実行力・コミュニケーション力・語学力`) or several episodes in one 400-character answer.
- **Problem**: Recruiters scan ES in seconds. Packing everything blurs the applicant's focus and leaves no room for concrete actions.
- **False-positive guard**: Keep two complementary traits only when a single episode proves both directly.
- **Before**:
  > 私の強みは分析力と行動力、さらに周囲を巻き込む調整力と語学力です。研究、アルバイト、留学のすべてでこれらを発揮しました。
- **After**:
  > 私の強みは、原因を要素ごとに切り分けて検証を重ねる力です。研究室で測定の再現性が落ちた際、手順を工程別に点検し、温度管理のばらつきを突き止めました。

---

## 4. Overclaiming and Inflated Certainty (`確信度の水増し`)

- **Words to watch**: `確立した`, `独創性を発揮した`, `誰でも再現できる`, `必ず大きく貢献できる`, `確信しています`, `革新する`
- **Problem**: Claims more than a student can prove and invites skeptical questioning in interviews.
- **False-positive guard**: Keep `確立した` only when a verified standard protocol or adopted framework was genuinely created by the applicant.
- **Before**:
  > 独創性を発揮して新たな解析手法を確立し、誰でも再現できるようにしました。入社後も必ず大きく貢献できると確信しています。
- **After**:
  > 研究の中で工夫したのは、条件設定を共通化し、同じ手順で再生成できる解析スクリプトを自作した点です。入社後は現場の方々と相談しながら評価手順の標準化を進めたいです。

---

## 5. Empty Learning and Summary Closers (`空虚な学び・本文の言い換え結び`)

- **Words to watch**: `多くのことを学びました`, `貴重な経験となりました`, `〜の重要性を実感しました` (without naming the actual behavior)
- **Problem**: Wastes the final 1–2 sentences on generic reflection or a summary of what the reader just read.
- **False-positive guard**: Short answers (<200 chars) may drop the closing reflection when space allows only the direct answer and evidence.
- **Before**:
  > この経験から、チームで協力することの大切さなど多くのことを学びました。大変貴重な経験となりました。
- **After**:
  > この経験から、進捗が滞ったときほど認識のずれを書き出し、各自の担当と期限を決め直す行動を身につけました。

---

## 6. Inanimate-Subject Metaphors and Translationese (`翻訳調・無生物主語`)

- **Words to watch**: `〜することができる` / `〜ことが可能` (repeated), `〜という観点から`, `〜することによって`, `〜を持っている` (`能力を持っている`), `浮き彫りにした`, `可能にしました`, `もたらしました`, `示唆しています`, `〜に他なりません`
- **Problem**: Reads like machine-translated Chinese or English prose and hides who actually took the action (`動作主`).
- **False-positive guard**: Keep at most one `〜することができました` per answer when expressing modest accomplishment after real effort.
- **Before**:
  > 条件を見直すことによって、誤差を低減することができました。この結果は、温度管理の重要性を浮き彫りにし、安定した評価を可能にしました。
- **After**:
  > 測定条件を見直し、誤差を半減させました。温度管理のばらつきが主因だと分かり、以降の評価条件を安定させました。

---

## 7. Chinese Collocation and Term Leakage (`中国語直訳・用語混入`)

- **Words to watch**: `計算コストが大きい`, `良率`, `制程`, `光刻`, `刻蚀`, `晶圆`, `调控`, `落地`
- **Problem**: Immediately breaks native readability and signals unedited translation from Chinese notes.
- **False-positive guard**: None for simplified Chinese terms. Always replace with native Japanese terms (`歩留まり`, `工程`, `リソグラフィ`, `エッチング`, `ウエハー`, `制御`, `現場への導入`, `計算時間がかかる`).
- **Before**:
  > 従来の計算手法は計算コストが大きく、量産現場への落地や良率改善につながらない課題がありました。
- **After**:
  > 従来の手法は計算時間がかかり、量産現場への導入や歩留まり改善につなげにくい課題がありました。

---

## 8. Subject-Predicate Drift and Long Clauses (`一文長・〜て連鎖・間接疑問`)

- **Words to watch**: sentences of 85+ characters, `〜て、〜て、`, `なぜ〜のかを明らかにする`, commas right after short subjects (`私は、`)
- **Problem**: Forces the reader to backtrack to pair the subject with its verb, failing the 5-second scan test.
- **False-positive guard**: Keep `私は、` if a long modifying clause follows and the comma genuinely prevents misparsing.
- **Before**:
  > 私は、なぜ膜厚が不均一になるのかを明らかにするため、条件を変更して、測定を繰り返して、データを比較して、ガス流量の影響が大きいことを突き止めました。
- **After**:
  > 私は膜厚が不均一になる要因を明らかにするため、成膜条件を変更しながら測定を重ねました。条件ごとのデータを比較し、ガス流量の偏りが主因であると特定しました。

---

## 9. AI Vocabulary, Empty Verbs, and Contrast Molds (`AI語彙・空虚な動詞・対比構文`)

- **Words to watch**: `不可欠`, `多角的`, `非常に重要`, `極めて重要`, `包括的`, `総合的`, `核心的`, `培う`, `言語化する`, `深掘りする`, `正面から向き合う`, `価値創出`, `シナジー`, `〜していきたいと思います`, repeated `AだけでなくB` / `AではなくB`
- **Problem**: Replaces concrete engineering or workplace actions with abstract varnish.
- **False-positive guard**: Keep at most one `AだけでなくB` or `AではなくB` per answer when correcting a genuine contrast or misconception.
- **Before**:
  > 研究で培った多角的な視点は品質改善に不可欠であり、課題を言語化して深掘りしていきたいと思います。単なる分析だけでなく、価値創出につなげたいです。
- **After**:
  > 実験データと計算結果を照合して原因を切り分ける手順は、工程異常の調査に直結します。原因特定にとどまらず、再発防止の条件提案まで担いたいです。

---

## 10. Tense Drift, `私は` Repetition, and Review-Site Citations (`時制・主語反復・口コミ引用`)

- **Words to watch**: `〜ようにしています` / `〜と感じています` / `〜ことが多くあります` for finished episodes; multiple `私は` or `私は` outside sentence 1; `OpenWork`, `口コミ`, `就活会議`, `ワンキャリア`
- **Problem**: Present-progressive tense blurs finished past actions with ongoing habits; repeated `私は` feels translated; citing review sites breaks sourcing boundaries and hurts credibility.
- **False-positive guard**: Keep `〜ています` for currently ongoing research or active daily habits (e.g., `現在も〜を心がけています`).
- **Before**:
  > 私はゼミで進行管理を担当しました。私は毎回事前に論点を共有するようにしています。OpenWorkの口コミでも調整力が重要と書かれていたため、貴社でも生かしたいです。
- **After**:
  > 私はゼミで進行管理を担当し、毎回事前に論点を共有するようにしました。関係部署間の調整が欠かせない貴社の開発現場でも、認識を揃えて議論を進める力を生かしたいです。

---

## 11. Stiff Template Cadence and Stamped Closings (`AI定型リズム・結びの量産`)

- **Words to watch**: `一方、〜が課題になると認識しています` followed by `〜と考えています`, `〜と言えるでしょう`, identical collaborative phrasing (`現場の皆様と共に〜実現したいです`) stamped across every answer, or four sentences all about the same length (55–65 chars).
- **Problem**: Even when every sentence is grammatically right, uniform cadence and stock transitions make the answer read like generated copy.
- **False-positive guard**: Natural `と認識しています` or `〜の皆様と共に` is acceptable once when it fits the applicant's tone; the problem is repeating the same mold across sentences or answers.
- **Before**:
  > 貴社は車載向け材料に注力しています。一方、量産時のばらつき抑制が課題になると認識しています。私の解析経験は課題解決に役立つと考えています。入社後は現場の皆様と共に品質向上を実現したいです。
- **After**:
  > 貴社が注力する車載向け封止材の量産評価に関心を持ち、志望しました。車載品は高い信頼性と生産性の両立が難しく、量産立ち上げ時のばらつき管理が鍵になると社員座談会で伺いました。測定データのばらつき要因を統計で切り分けてきた経験は、初期評価の絞り込みに役立ちます。入社後は開発や製造の方々と議論しながら、安定した評価条件の構築に携わりたいです。

---

## Two-Pass Check (Run Before Final Output)

1. **Pass 1 (Recruiter and Logic Check)**:
   - Can an HR reader grasp the direct answer and 1–2 selling points in 5 seconds?
   - Does `志望動機` survive the Competitor-Swap Test and stay company-centered?
   - Does every claim stay within supplied or officially verified facts?
2. **Pass 2 (Cadence and Naturalness Check)**:
   - Ask directly: *"Which sentence still sounds like a template, AI summary, or Chinese translation?"*
   - Read aloud once: verify varied sentence lengths, varied closing verbs (`学びました` / `身につけました` / `生かしたいです` / `確かめたいです` / `携わりたいです`), and natural spoken plausibility.

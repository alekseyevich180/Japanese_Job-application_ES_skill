# Semiconductor ES Playbook

This playbook converts semiconductor knowledge into an application argument. It must not be used to decorate an ES with terminology.

## 1. The Four-Link Argument

Build semiconductor 志望動機 with four links:

```text
problem that matters in the target process/product
→ verified company capability or role
→ applicant evidence that transfers
→ concrete contribution or learning direction
```

Example logic, not reusable wording:

```text
薄膜形成では表面反応と膜厚均一性の理解が重要
→ target role develops deposition processes
→ applicant analyzed adsorption/reaction and compared calculation with spectra
→ use that model–experiment discipline to narrow process hypotheses
```

The company link must come from current official sources. The applicant-evidence link must come from user-provided facts.

## 2. Segment-Specific Emphasis

### Equipment company

Emphasize the physical/chemical phenomenon inside the tool, customer process performance, repeatability, uptime, and experiment–model iteration.

Useful Japanese:

- 装置内で生じる現象をモデル化し、実験結果との照合を通じて仮説を絞り込む
- 膜厚均一性や欠陥発生に影響する因子を整理する
- 装置条件とプロセス結果の関係を明らかにする
- 顧客ごとの課題を工程条件へ落とし込む

Avoid saying only 「最先端の装置に携わりたい」.

### Materials company

Emphasize structure/property/process relationships, purity, formulation, surface/interface behavior, qualification, reproducibility, and production transfer.

Useful Japanese:

- 分子構造と成膜特性の関係を捉える
- 表面分析と計算結果を組み合わせて反応機構を検討する
- ロット間ばらつきを抑え、安定供給につながる評価方法を構築する
- 顧客工程で求められる特性から材料設計へ遡る

Avoid treating a material as a generic consumable.

### Device or fab

Emphasize device performance, process integration, yield, reliability, variation, and manufacturability.

Useful Japanese:

- 単位工程だけでなく、前後工程を含めて特性変動の要因を捉える
- 欠陥の発生工程を切り分け、歩留まり改善につなげる
- 材料・構造・電気特性の関係を検証する
- 量産条件下での再現性と信頼性を高める

Avoid claiming that advanced nodes are the only meaningful work.

### Inspection, metrology, and test

Emphasize sensitivity, throughput, false detections, failure isolation, application knowledge, and data interpretation.

Useful Japanese:

- 画像特徴と工程情報を組み合わせて欠陥原因を切り分ける
- 見逃しと過検出の双方を抑える
- 計測結果を工程改善へつなげる
- 再現性のある評価フローを構築する

Avoid equating generic image classification with production-ready defect inspection.

### Manufacturing AI and automation

Emphasize decisions and workflow integration, not AI novelty.

Useful Japanese:

- 装置ログ、計測値、実験条件を対応づける
- 異常の兆候を早期に把握し、確認すべき工程を絞り込む
- 計算条件と失敗原因を追跡可能な形で蓄積する
- 熟練者の判断を置き換えるのではなく、検討材料を再利用しやすくする

Avoid 「AIで製造を革新する」 unless a concrete deployed result supports it.

### Simulation, EDA, and TCAD

Emphasize model purpose, calibration, numerical method, software reliability, and the engineering decision supported.

Useful Japanese:

- 物理モデルの仮定と適用範囲を明確にする
- 実験値との差からモデルまたはパラメータを見直す
- 入力条件、実行ログ、解析結果を再現可能な形で管理する
- 複数の解析工程を接続し、設計判断までの時間を短縮する

Avoid listing COMSOL, Ansys, Sentaurus, VASP, or Python without explaining what was solved.

### Packaging and thermal/reliability

Emphasize heterogeneous integration, bonding, interfaces, heat, warpage, signal/power integrity, and long-term reliability.

Useful Japanese:

- 材料界面と熱応力が信頼性に及ぼす影響を評価する
- チップ単体ではなく、パッケージを含む系として性能を捉える
- 接合条件と不良モードの関係を整理する

## 3. Research Summary for Recruiters

Use this order:

1. What problem is studied, in plain Japanese.
2. Why the problem matters scientifically or industrially.
3. What the applicant actually did.
4. What was difficult or original.
5. What was found, improved, or is still being investigated.
6. Which transferable capability follows.

Prefer:

> 酸化物表面に分子が吸着する過程を原子スケールで明らかにするため、第一原理計算と分子動力学法を用いて反応経路を比較しました。

Over:

> DFT、MD、MLIP、XPS、Pythonなどの最先端技術を駆使して研究しました。

The first sentence explains the question and use of the methods. The second only inventories tools.

## 4. Expressing Transfer Without Overclaiming

Direct fit:

> ALDにおける前駆体の吸着と表面反応を扱った経験を、成膜初期過程の解析に活かしたいです。

Adjacent fit:

> 対象材料は異なりますが、吸着構造を仮定し、計算結果を分光データと照合して反応機構を絞り込んだ経験は、材料評価でも活かせると考えています。

Developmental fit:

> デバイスシミュレーションの実務経験はありませんが、数値モデルの妥当性を実験結果から検証してきた経験を基盤に、デバイス物理とTCADを学びたいです。

The qualification in the latter two versions increases credibility; it is not excessive humility.

## 5. Semiconductor Career Plan

Avoid job-title fantasies disconnected from the recruiting track. Build three horizons:

- Initial: learn the company's equipment/material/device and execute reliable analysis or experiments.
- Middle: connect model, measurement, and process data to solve cross-functional problems.
- Later: lead a reusable development method, customer solution, or technology platform grounded in demonstrated expertise.

Keep the plan tied to the role's actual career path verified from recruiting material.

## 6. Company-Specificity Test

Remove the company name and ask:

- Could this paragraph be sent unchanged to a competitor?
- Does it identify a verified product, process, material, customer problem, or working model?
- Does the applicant's evidence connect to that item through a scientific or operational mechanism?

If only values, global scale, growth, training, or “advanced technology” remain, the answer is not tailored.

## 7. Interview Follow-Up

Prepare evidence for:

- なぜ半導体業界なのか。電子・材料・化学・機械など他業界ではなく、どの課題に取り組みたいのか。
- なぜデバイス、装置、材料、検査、EDAの中でこの領域なのか。
- 研究対象と応募先の技術は何が同じで、何が異なるのか。
- シミュレーションと実験が一致しなかった例はあるか。何を見直したか。
- 量産、歩留まり、スループット、コストを研究とどう両立して考えるか。
- 使用した手法やソフトウェアで、本人が判断した部分はどこか。
- 入社後に最初に補う必要がある知識は何か。

## 8. Freshness and Verification

Before finalizing a company-specific answer, verify current product names, organizational terms, recruiting role, strategy, and numerical claims from primary sources. Source notes are discovery aids, not final citations. If current verification is unavailable, omit the unstable claim or label it as an assumption.

# Output Patterns

## New Draft (`write` / `tailor`)

```text
## 完成稿
[Natural Japanese ES prose]

## 文字数
[Exact count; note raw vs whitespace-excluded when a limit applies]

## 改善ポイント・設計意図
- 会社・職種との接続: ...
- 絞り込んだ強み（1〜2点）: ...
- 自然さ・ lint 判断（意図的に残した表現があれば理由）: ...

## 不足情報・確認事項（該当がある場合のみ）
- ...
```

## Revision (`revise`)

```text
## 修正版
[Revised Japanese ES prose]

## 文字数
[Before -> After, noting counting convention]

## 主な修正点
- ...

## 原文で弱かった点
- ...
```

## Adversarial Review (`es-reviewer`)

```text
### 1. Verdict
PASS | REVISE | MISSING EVIDENCE — one-sentence rationale + character count status.

### 2. Blocking Issues (Must Fix)
- 「quote」 -> reason -> concrete fix direction

### 3. Polish Suggestions (Optional)
- ... (explicitly noting any lint false positives to keep)

### 4. 面接深掘り質問
1. ...（準備すべき根拠: ...）
```

## Chinese Notes For The User

When the user is Chinese-speaking, add concise Chinese notes only where they clarify structure, terminology, or missing evidence:

```text
中文说明：
这版把志望动机重心从“介绍个人研究”改成了“具体事业部工序 + 岗位难点 + 入社后协动”，个人经历压缩到 1 句并对齐到同一工序颗粒度。
```

## Multiple Versions

When the user explicitly asks for variants, produce genuinely distinct versions rather than cosmetic synonyms:

- **Standard**: balanced, company-anchored, interview-safe.
- **Sharper Fit**: tighter focus on one business unit, product, or role pain point.
- **Compact**: compressed for strict limits while preserving the direct answer and concrete action/company link.
- **Natural / Conversational**: lighter written tone closer to spoken interview cadence.

## Character Limit

If the user gives a limit:

- Verify counts with `scripts/quality/es_lint.py` (which outputs both total and per-answer counts for raw and whitespace-excluded modes).
- Prefer preserving concrete action, role pain point, and company link over decorative phrasing.
- Confirm the target platform's counting convention (with/without spaces or newlines) instead of assuming one rule.

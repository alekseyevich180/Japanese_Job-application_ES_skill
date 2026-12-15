# Naturalness and Diagnosis Workflow

This file contains the operational detail for the vendored Natural Japanese core. Resolve `<skill-root>` as the directory containing the parent `SKILL.md`.

## Modes

- `quick`: one ordinary ES answer; run both lint layers, judge findings once, reread aloud.
- `full`: several connected answers or an explicitly careful review; add reading-load, structure, terminology, and cross-answer consistency.
- `score`: diagnose without rewriting; read `vendor/natural-japanese/references/diagnose.md` first.
- `exp`: opt-in semantic analysis; explain that first use downloads a large model stack and obtain any required network approval.

## Commands

Upstream morphology-aware lint:

```text
uv run <skill-root>/vendor/natural-japanese/scripts/lint.py <draft> --json --genre business
```

ES-specific lint and character counts:

```text
python <skill-root>/scripts/quality/es_lint.py <draft> --json --limit <N>
```

For a semiconductor application, add `--semiconductor` to detect Chinese terminology leakage and generic technical-fit claims:

```text
python <skill-root>/scripts/quality/es_lint.py <draft> --json --limit <N> --semiconductor
```

The ES lint also checks the rules in `references/es/revision-rules.md` (中黒 lists, abbreviations without a full name, tense, particles, 「私は」 and 「ことができました」 counts per answer, repeated closings across answers, generic company praise, vague research transfer, and review-site citations). It treats each Japanese paragraph as one answer. Add `--single-answer` when one answer spans several paragraphs, and `--allow NAME,NAME` to skip company, product, or software names in `abbreviation_first_use`.

Full review:

```text
uv run <skill-root>/vendor/natural-japanese/scripts/lint.py <draft> --json --genre business --reading-load
uv run <skill-root>/vendor/natural-japanese/scripts/outline.py <draft> --json
uv run <skill-root>/vendor/natural-japanese/scripts/terms.py <draft> --json
```

Experimental semantic review:

```text
uv run <skill-root>/vendor/natural-japanese/scripts/semantic.py <draft> --json
```

Use the upstream `business` profile as the nearest calibrated genre, but remember that a short ES may be below statistical thresholds. `outline.py` is most useful for multi-answer files; `terms.py` is especially useful for research summaries and technical roles.

If `uv` is unavailable, run the dependency-free ES lint where Python exists and use `vendor/natural-japanese/references/manual-checklist.md`.

## Upstream Reference Routing

- New draft or substantial rewrite: `vendor/natural-japanese/references/writing-constitution.md`.
- Formulaic-language finding: `vendor/natural-japanese/references/forbidden-patterns.md`.
- Translationese finding or Chinese-to-Japanese conversion: `vendor/natural-japanese/references/translationese.md`.
- General readability review: `vendor/natural-japanese/references/readability-principles.md`.
- Persistent hard-to-read sentence: `vendor/natural-japanese/references/readability-antipatterns.md`.
- Finding judgment, divergence, and convergence: `vendor/natural-japanese/references/revision-guide.md`.
- Genre-calibrated threshold interpretation: `vendor/natural-japanese/references/genre-notes.md`.
- Naturalness scoring: `vendor/natural-japanese/references/diagnose.md`.
- Concrete before/after example: `vendor/natural-japanese/references/examples.md`.

The upstream `references/doctypes/` are retained for source completeness but are not ES formats. Use `references/es/frameworks.md` instead.

## Finding Judgment and Convergence

Classify every material finding as:

- `revise`: genuinely vague, repetitive, translated, inflated, or hard to parse;
- `keep`: accurate and natural in context, with a brief reason in temporary notes.

Do not optimize for zero findings. Preserve concrete facts, necessary technical terms, deliberate contrasts, and applicant-specific voice. After revision, rerun both lint layers. Pass the previous upstream JSON through `--baseline` to separate resolved, new, and persisting findings.

Stop when every material finding has been judged, no revision creates a new material problem, the prompt is answered, the character limit is satisfied under the target form's convention, and the text reads smoothly aloud. Delete temporary drafts, JSON, baselines, and decision ledgers unless the user asks to retain them.

## Scoring

For `score`, follow the formula, bands, and report format in `vendor/natural-japanese/references/diagnose.md`.

- `quick`: upstream lint plus ES lint.
- `full`: add reading-load, structure, terminology, and manual readability review.
- `exp`: add semantic analysis.

Report the score, strongest reasons, representative evidence, and uncertainty caused by the short length of an ES. Do not rewrite unless separately requested.

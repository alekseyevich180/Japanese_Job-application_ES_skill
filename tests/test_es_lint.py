#!/usr/bin/env python3
"""Unit tests for skills/japanese-es-writing/scripts/quality/es_lint.py."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
LINT_PATH = REPO_ROOT / "skills" / "japanese-es-writing" / "scripts" / "quality" / "es_lint.py"

spec = importlib.util.spec_from_file_location("es_lint", LINT_PATH)
assert spec and spec.loader
es_lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(es_lint)


def categories(text: str, **kwargs) -> set[str]:
    return {item["category"] for item in es_lint.lint(text, **kwargs)}


class EsLintTests(unittest.TestCase):
    def test_clean_company_centered_es_has_no_findings(self) -> None:
        draft = (
            "貴社の成膜装置事業が手掛ける原子層堆積（ALD）工程の均一性向上に携わりたく、志望します。"
            "中期経営計画で注力する次世代メモリ向け装置では、顧客ごとのプロセス要求とスループットの両立が課題になると説明会で伺いました。"
            "実験と第一原理計算を照合して表面反応の要因を切り分けてきた経験は、初期条件の仮説検証に役立ちます。"
            "入社後はプロセス開発担当として現場の方々と議論しながら、成膜条件の最適化を進めたいです。"
        )
        self.assertEqual(es_lint.lint(draft, semiconductor=True), [])

    def test_generic_praise_vague_transfer_and_review_citation(self) -> None:
        draft = (
            "私は研究経験を活かし、高い技術力で業界をリードする貴社の発展に貢献したいと考え志望しました。"
            "OpenWorkの口コミを見て、業務の厳しさも理解しました。"
        )
        cats = categories(draft, semiconductor=True)
        self.assertIn("generic_company_praise", cats)
        self.assertIn("vague_transfer", cats)
        self.assertIn("review_site_citation", cats)
        self.assertNotIn("semiconductor_generic_fit", cats)

    def test_inanimate_metaphor_and_ai_hedging_closer(self) -> None:
        draft = (
            "この結果は温度管理の課題を浮き彫りにし、安定した評価を可能にしました。"
            "以上の点から、事前検証の重要性は高いと言えるでしょう。"
        )
        cats = categories(draft)
        self.assertIn("inanimate_metaphor", cats)
        self.assertIn("ai_hedging_closer", cats)

    def test_empty_ai_verbs_and_stiff_translationese(self) -> None:
        draft = (
            "課題を言語化して深掘りしていきたいと思います。"
            "この工程ではばらつき管理が課題になると認識しています。改善は不可欠に他なりません。"
        )
        cats = categories(draft)
        self.assertIn("ai_vocabulary", cats)
        self.assertIn("stiff_translationese", cats)

    def test_abbreviation_first_use_and_allow_guard(self) -> None:
        bad = (
            "研究ではGaNの界面欠陥を調べ、熱処理条件を見直しました。"
            "さらにSEMで表面形状を確認し、再現性を高めました。"
        )
        self.assertIn("abbreviation_first_use", categories(bad))
        self.assertNotIn("abbreviation_first_use", categories(bad, allow={"GaN"}))

        good = (
            "研究では窒化ガリウム（GaN）の界面欠陥を調べ、熱処理条件を見直しました。"
            "さらにSEMで表面形状を確認し、再現性を高めました。"
        )
        self.assertNotIn("abbreviation_first_use", categories(good))

    def test_nakaguro_list_vs_katakana_foreign_name(self) -> None:
        bad = (
            "材料・プロセス・評価の各段階を見直し、手順を整理しました。"
            "結果を共有し、測定のばらつきを抑えました。"
        )
        self.assertIn("nakaguro_list", categories(bad))

        good = (
            "ファン・デル・ワールス相互作用の影響を確認し、計算条件を見直しました。"
            "実験値と照合し、誤差の原因を特定しました。"
        )
        self.assertNotIn("nakaguro_list", categories(good))

    def test_first_person_and_tense_and_overclaim(self) -> None:
        bad = (
            "私はゼミで進行管理を担当し、独自の評価手法を確立しました。"
            "私は毎回事前に論点を共有するようにしています。"
        )
        cats = categories(bad)
        self.assertIn("first_person_count", cats)
        self.assertIn("overclaim", cats)
        self.assertIn("tense_check", cats)

    def test_multi_answer_counts_and_repeated_closing(self) -> None:
        doc = (
            "## Q1 自己PR\n\n"
            "私の強みは原因を切り分けて検証を重ねる力です。実験の再現性が低下した際、手順を工程別に点検して温度の偏りを特定し、手順を整えました。この経験から、前提を疑い検証を重ねることの大切さを学びました。\n\n"
            "## Q2 ガクチカ\n\n"
            "学生時代に最も力を入れたのは共同研究の進行改善です。認識のずれによる手戻りが続いたため、週次の確認項目を整理して共有しました。この経験から、認識を言語化して揃えることの大切さを学びました。\n"
        )
        clean = es_lint.visible_text(doc)
        units = es_lint.answer_units(clean, single=False)
        self.assertEqual(len(units), 2)
        counts = es_lint.answer_counts(units, limit=120)
        self.assertEqual(len(counts), 2)
        self.assertTrue(all(row["within_limit_no_whitespace"] for row in counts))
        cats = categories(doc)
        self.assertIn("repeated_closing", cats)
        self.assertIn("repeated_closing_opening", cats)


if __name__ == "__main__":
    unittest.main()

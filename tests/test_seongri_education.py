"""Automated test suite for Seongri-Education CLI, Web assets, and Research analytics."""

import io
from pathlib import Path
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "application" / "seongri_cli"))
sys.path.insert(0, str(ROOT / "research"))

import evaluation_analysis  # noqa: E402
import seongri_app  # noqa: E402
from storage import CultivationStore  # noqa: E402
from texts import PASSAGES, STAGES, search_passages  # noqa: E402


class TestSeongriCLI(unittest.TestCase):
    def test_passages_and_search(self) -> None:
        self.assertGreaterEqual(len(PASSAGES), 10)
        self.assertEqual(len(STAGES), 6)
        hits = search_passages("신독")
        self.assertGreaterEqual(len(hits), 1)
        self.assertTrue(any("신독" in p.chapter or "愼獨" in p.hanja for p in hits))

    def test_store_lifecycle_and_validation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            store = CultivationStore(Path(tmp) / "journal.json")
            store.mark_stage_complete("ipji")
            store.mark_stage_complete("geogyeong")
            store.add_meditation(10, "고요함", "호흡 집중 완료")
            store.add_inquiry(
                title="정직한 보고",
                bakhak="수치 확인",
                simmun="팀과 고객 영향",
                sinsa="혈구지도 적용",
                myeongbyeon="의리 우선",
                dokhaeng="정확히 보고",
            )
            store.add_reflection(
                scores={"ipji": 5, "geogyeong": 4, "gungri": 4, "yeokhaeng": 3, "seongchal": 5, "susin": 4},
                jagyeom="약속을 지킴",
                ilsin="내일은 더 침착하게 말하기",
            )
            rep = store.summary_report()
            self.assertEqual(rep["completed_stages_count"], 2)
            self.assertEqual(rep["meditation_total_minutes"], 10)
            self.assertEqual(rep["inquiry_count"], 1)
            self.assertEqual(rep["reflection_count"], 1)
            self.assertEqual(rep["recommended_focus"], "yeokhaeng")

            with self.assertRaises(ValueError):
                store.mark_stage_complete("invalid_stage")
            with self.assertRaises(ValueError):
                store.add_meditation(0, "bad")
            with self.assertRaises(ValueError):
                store.add_reflection({"ipji": 6}, "a", "b")

    def test_cli_end_to_end(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db = str(Path(tmp) / "cli_journal.json")
            buf = io.StringIO()
            with redirect_stdout(buf):
                self.assertEqual(seongri_app.run_cli(["--store", db, "quote", "--index", "0"]), 0)
                self.assertEqual(seongri_app.run_cli(["--store", db, "search", "명덕"]), 0)
                self.assertEqual(seongri_app.run_cli(["--store", db, "complete", "ipji"]), 0)
                self.assertEqual(
                    seongri_app.run_cli(["--store", db, "meditate", "--minutes", "5", "--mood", "평온"]),
                    0,
                )
                self.assertEqual(
                    seongri_app.run_cli(
                        [
                            "--store",
                            db,
                            "reflect",
                            "--ipji",
                            "5",
                            "--geogyeong",
                            "4",
                            "--gungri",
                            "4",
                            "--yeokhaeng",
                            "4",
                            "--seongchal",
                            "5",
                            "--susin",
                            "4",
                            "--jagyeom",
                            "성실 실천",
                            "--ilsin",
                            "집중 강화",
                        ]
                    ),
                    0,
                )
                self.assertEqual(seongri_app.run_cli(["--store", db, "report"]), 0)
            out = buf.getvalue()
            self.assertIn("영조대왕 어제", out)
            self.assertIn("완료 단계      : 1 / 6", out)
            self.assertIn("거경 정좌 누적 : 5분", out)


class TestWebAssets(unittest.TestCase):
    def test_web_files_present_and_linked(self) -> None:
        web_dir = ROOT / "application" / "web"
        html = (web_dir / "index.html").read_text(encoding="utf-8")
        css = (web_dir / "styles.css").read_text(encoding="utf-8")
        data_js = (web_dir / "data.js").read_text(encoding="utf-8")
        app_js = (web_dir / "app.js").read_text(encoding="utf-8")

        self.assertIn("Seongri-Education", html)
        self.assertIn('src="data.js"', html)
        self.assertIn('src="app.js"', html)
        self.assertIn("--bg-hanji", css)
        self.assertIn("SEONGRI_DATA", data_js)
        self.assertIn("renderRadar", app_js)


class TestTranslation(unittest.TestCase):
    def test_jungyong_is_complete_and_unabridged(self) -> None:
        text = (ROOT / "translation" / "05_jungyong_full_translation.md").read_text(encoding="utf-8")
        for number in range(1, 34):
            self.assertIn(f"### 제{number}장 ", text)
        self.assertNotIn("…", text)
        for phrase in ("修身則道立", "今夫天", "百世以俟聖人而不惑，知人也", "溥博如天", "以永終譽"):
            self.assertIn(phrase, text)


class TestResearchPipeline(unittest.TestCase):
    def test_pilot_generation_and_statistical_analysis(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "pilot.csv"
            evaluation_analysis.generate_synthetic_pilot(csv_path, n_per_group=30, seed=2026)
            summary = evaluation_analysis.evaluate_dataset(csv_path)

            self.assertEqual(summary["n_total"], 60)
            self.assertGreater(summary["reliability"]["sccs_pre_cronbach_alpha"], 0.70)
            sccs_res = summary["outcomes"]["sccs_total"]
            self.assertGreater(sccs_res["did"]["did_effect"], 0.35)
            self.assertLess(sccs_res["did"]["p_approx"], 0.01)
            self.assertGreater(sccs_res["ancova"]["treatment_adj_effect"], 0.35)


if __name__ == "__main__":
    unittest.main()

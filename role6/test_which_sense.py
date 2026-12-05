"""Checks for the which-sense counts. The rows here are made up."""

import tempfile
import unittest
from pathlib import Path

from which_sense import (
    load_predictions,
    macro_f1,
    occlusion_drops,
    reliance,
    summarise,
    summarise_by_condition,
    write_report,
    main,
)


def row(example_id, y_true, both, no_camera, no_touch, condition=None):
    item = {
        "example_id": example_id,
        "y_true": y_true,
        "pred_both": both,
        "pred_no_camera": no_camera,
        "pred_no_touch": no_touch,
    }
    if condition is not None:
        item["condition"] = condition
    return item


class RelianceTests(unittest.TestCase):
    def test_four_buckets_and_a_miss(self):
        rows = [
            row("1", "paper", "paper", "plastic", "paper"),
            row("2", "metal", "metal", "metal", "plastic"),
            row("3", "glass", "glass", "glass", "glass"),
            row("4", "wood", "wood", "rubber", "fabric"),
            row("5", "rubber", "wood", "rubber", "rubber"),
        ]
        self.assertEqual(reliance(rows[0]), "camera_necessary")
        self.assertEqual(reliance(rows[1]), "touch_necessary")
        self.assertEqual(reliance(rows[2]), "either_sufficient")
        self.assertEqual(reliance(rows[3]), "both_required")
        self.assertEqual(reliance(rows[4]), "fusion_wrong")

        summary = summarise(rows)
        self.assertEqual(summary["n"], 5)
        self.assertEqual(summary["fusion_right"], 4)
        self.assertEqual(summary["buckets"]["camera_necessary"], 1)
        self.assertEqual(summary["buckets"]["touch_necessary"], 1)
        self.assertEqual(summary["buckets"]["either_sufficient"], 1)
        self.assertEqual(summary["buckets"]["both_required"], 1)
        self.assertEqual(summary["buckets"]["fusion_wrong"], 1)
        self.assertAlmostEqual(summary["shares"]["camera_necessary"], 0.25)
        self.assertAlmostEqual(summary["accuracy"]["both"], 0.8)

    def test_macro_f1_over_true_classes(self):
        y_true = ["a", "a", "b", "b"]
        y_pred = ["a", "b", "b", "b"]
        self.assertAlmostEqual(macro_f1(y_true, y_pred), (2 / 3 + 0.8) / 2)

    def test_conditions_are_separate(self):
        rows = [
            row("1", "paper", "paper", "paper", "paper", "clean"),
            row("2", "paper", "plastic", "plastic", "paper", "dark"),
        ]
        by_condition = summarise_by_condition(rows)
        self.assertEqual(set(by_condition), {"clean", "dark"})
        self.assertEqual(by_condition["clean"]["buckets"]["either_sufficient"], 1)
        self.assertEqual(by_condition["dark"]["buckets"]["fusion_wrong"], 1)

    def test_occlusion_drop_marks_the_cell_that_carries_the_score(self):
        def score_fn(hidden):
            if hidden == (1, 0):
                return 0.2
            return 0.9

        drops = occlusion_drops(score_fn, grid=2)
        self.assertAlmostEqual(drops[1][0], 0.7)
        self.assertAlmostEqual(drops[0][0], 0.0)
        self.assertAlmostEqual(drops[0][1], 0.0)

    def test_csv_round_trip_and_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            source = folder / "predictions.csv"
            source.write_text(
                "example_id,y_true,pred_both,pred_no_camera,pred_no_touch\n"
                "1,paper,paper,plastic,paper\n",
                encoding="utf-8",
            )
            loaded = load_predictions(source)
            self.assertEqual(reliance(loaded[0]), "camera_necessary")
            out = folder / "report.md"
            text = write_report(source, out)
            self.assertIn("camera_necessary", text)
            self.assertIn("1", text)
            self.assertTrue(out.is_file())
            self.assertEqual(main([str(folder / "missing.csv")]), 2)

    def test_missing_column_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text("example_id,y_true\n1,paper\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_predictions(path)


if __name__ == "__main__":
    unittest.main()

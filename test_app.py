import io
import unittest
from contextlib import redirect_stdout
from app import main
from pathlib import Path
from app import evaluate, load_data, predict, train


class ProjectTests(unittest.TestCase):
    def test_no_argument_demo(self):
        output = io.StringIO()
        with redirect_stdout(output):
            main([])
        self.assertIn("baseline_mae", output.getvalue())

    def test_fixture_outperforms_mean_baseline(self):
        features, outcomes = load_data((Path(__file__).parent / "data/students.csv"))
        result = evaluate(features, outcomes)
        self.assertEqual(result["test_rows"], 60)
        self.assertLess(result["mae"], result["baseline_mae"])
        model = train(features, outcomes)
        low, high = predict(model, [[1, 50, 30], [20, 90, 90]])
        self.assertTrue(0 <= low < high <= 100)
        with self.assertRaises(ValueError):
            predict(model, [[1, 101, 50]])


if __name__ == "__main__":
    unittest.main()

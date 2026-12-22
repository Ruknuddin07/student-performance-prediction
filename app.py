"""Student Performance Prediction command-line demo."""

import argparse
import sys
import csv
import json
from pathlib import Path

from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["study_hours", "attendance", "prior_score"]


def validate_features(row):
    if len(row) != 3 or not all(0 <= value <= limit
                                for value, limit in zip(row, [168, 100, 100])):
        raise ValueError("Use study hours from 0 to 168 and two scores from 0 to 100.")
    return row


def load_data(path):
    with path.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    features = [validate_features([float(row[key]) for key in FEATURES]) for row in rows]
    outcomes = [float(row["final_score"]) for row in rows]
    if not outcomes or not all(0 <= score <= 100 for score in outcomes):
        raise ValueError("Provide final scores from 0 to 100.")
    return features, outcomes


def train(features, outcomes):
    return make_pipeline(StandardScaler(), Ridge(alpha=1.0)).fit(features, outcomes)


def predict(model, rows):
    return model.predict([validate_features(row) for row in rows]).clip(0, 100)


def evaluate(features, outcomes):
    x_train, x_test, y_train, y_test = train_test_split(
        features, outcomes, test_size=0.25, random_state=42)
    predicted = predict(train(x_train, y_train), x_test)
    baseline = DummyRegressor(strategy="mean").fit(x_train, y_train).predict(x_test)
    return dict(test_rows=len(y_test), mae=mean_absolute_error(y_test, predicted),
                rmse=root_mean_squared_error(y_test, predicted),
                baseline_mae=mean_absolute_error(y_test, baseline),
                baseline_rmse=root_mean_squared_error(y_test, baseline))


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=Path(__file__).parent / "data/students.csv")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--evaluate", action="store_true")
    action.add_argument("--predict", type=float, nargs=3,
                        metavar=("HOURS", "ATTENDANCE", "PRIOR_SCORE"))
    if not argv:
        argv = ["--evaluate"]
    args = parser.parse_args(argv)
    try:
        features, outcomes = load_data(args.data)
        result = (evaluate(features, outcomes) if args.evaluate else
                  dict(predicted_score=float(predict(train(features, outcomes), [args.predict])[0])))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

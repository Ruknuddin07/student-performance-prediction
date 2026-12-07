import csv
import random
from pathlib import Path

from app import FEATURES


def generate(path, seed=2027, count=240):
    randomizer = random.Random(seed)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.writer(target)
        writer.writerow([*FEATURES, "final_score"])
        for _ in range(count):
            hours = randomizer.randint(0, 25)
            attendance = randomizer.randint(40, 100)
            prior = randomizer.randint(25, 100)
            final = 5 + 0.65 * hours + 0.23 * attendance + 0.58 * prior
            final += randomizer.gauss(0, 4)
            writer.writerow([hours, attendance, prior, round(min(100, max(0, final)), 2)])


if __name__ == "__main__":
    generate(Path(__file__).parent / "data/students.csv")

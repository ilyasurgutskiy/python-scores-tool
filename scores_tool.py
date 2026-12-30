import csv
import json


class Scores:
    def __init__(self):
        self.scores = {}        # name -> list[float]
        self.bad_count = 0

    def get_score(self, raw):
        """Превращает строку в число 0..100, иначе ValueError."""
        if raw is None:
            raise ValueError("пустое значение")
        if isinstance(raw, str) and raw.strip() == "":
            raise ValueError("пустая строка")
        score = float(raw)
        if score < 0 or score > 100:
            raise ValueError("вне диапазона 0..100")
        return score

    def add_score(self, name, raw):
        """Добавляет один балл человеку; плохой — увеличивает bad_count."""
        try:
            value = self.get_score(raw)
        except (ValueError, TypeError):
            self.bad_count += 1
            return
        self.scores.setdefault(name, []).append(value)

    def best(self, name):
        values = self.scores.get(name)
        return max(values) if values else None

    def average(self, name):
        values = self.scores.get(name)
        return sum(values) / len(values) if values else None

    def overall_stats(self):
        all_values = [v for vs in self.scores.values() for v in vs]
        return {
            "good_count": len(all_values),
            "bad_count": self.bad_count,
            "average": sum(all_values) / len(all_values) if all_values else None,
            "max": max(all_values) if all_values else None,
        }


def read_rows(path="scores.csv"):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def build_report(rows):
    scores = Scores()
    for row in rows:
        # name может отсутствовать/быть пустым — считаем строку плохой
        name = (row.get("name") or "").strip()
        raw_score = row.get("score")
        if not name:
            scores.bad_count += 1
            continue
        scores.add_score(name, raw_score)

    per_person = {
        name: {
            "best": scores.best(name),
            "average": scores.average(name),
        }
        for name in scores.scores
    }

    return {
        "per_person": per_person,
        "overall": scores.overall_stats(),
    }


def write_report(report, path="report.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)


def main():
    rows = read_rows("scores.csv")
    report = build_report(rows)
    write_report(report, "report.json")


if __name__ == "__main__":
    main()
import json
import pytest
from scores_tool import Scores, read_rows, build_report, write_report


def test_get_score_ok():
    assert Scores().get_score("90") == 90.0
    assert Scores().get_score("0") == 0.0
    assert Scores().get_score("100") == 100.0


@pytest.mark.parametrize("raw", ["", "   ", "abc", "105", "-1", None])
def test_get_score_bad(raw):
    with pytest.raises(ValueError):
        Scores().get_score(raw)


def test_add_score_counts_bad():
    s = Scores()
    s.add_score("Аня", "90")
    s.add_score("Аня", "abc")
    s.add_score("Аня", "")
    s.add_score("Аня", "105")
    assert s.scores == {"Аня": [90.0]}
    assert s.bad_count == 3


def test_best_and_average():
    s = Scores()
    for v in ["90", "70", "80"]:
        s.add_score("Аня", v)
    assert s.best("Аня") == 90.0
    assert s.average("Аня") == 80.0


def test_missing_person():
    s = Scores()
    assert s.best("Нет такого") is None
    assert s.average("Нет такого") is None


def test_overall_stats():
    s = Scores()
    s.add_score("Аня", "90")
    s.add_score("Боря", "50")
    s.add_score("Боря", "abc")
    stats = s.overall_stats()
    assert stats == {
        "good_count": 2,
        "bad_count": 1,
        "average": 70.0,
        "max": 90.0,
    }


def test_build_report_end_to_end():
    rows = [
        {"name": "Аня", "score": "90", "city": "Москва"},
        {"name": "Аня", "score": "70", "city": "Москва"},
        {"name": "Боря", "score": "abc", "city": "Питер"},
        {"name": "", "score": "50", "city": "Казань"},
    ]
    report = build_report(rows)
    assert report["per_person"]["Аня"] == {"best": 90.0, "average": 80.0}
    assert report["overall"]["good_count"] == 2
    assert report["overall"]["bad_count"] == 2
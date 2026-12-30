# Python Scores Tool

Маленький инструмент: читает `scores.csv`, валидирует баллы,
считает статистику по людям и общую, пишет отчёт в `report.json`.

## Что делает

1. Читает `scores.csv` с колонками `name,score,city`.
2. Пропускает плохие строки и считает их:
   - нечисло (`abc`),
   - пустое значение (``),
   - балл вне диапазона `0..100`,
   - пустое имя.
3. Считает для каждого человека `best` и `average`,
   а также общую статистику: `good_count`, `bad_count`, `average`, `max`.
4. Пишет результат в `report.json`.

## Структура проекта

    Итоговый проект по Python/
    ├── README.md
    ├── requirements.txt
    ├── .gitignore
    ├── scores_tool.py       # основной код
    ├── test_scores_tool.py  # тесты
    ├── scores.csv           # пример входных данных
    └── report.json          # результат (создаётся при запуске)

## Требования

- Python 3.10+
- pytest (для тестов)

## Установка

    git clone <url>
    cd python-scores-tool
    python -m venv venv
    source venv/bin/activate      # Windows: venv\Scripts\activate
    pip install -r requirements.txt

## Запуск

    python scores_tool.py

Читает `scores.csv` из текущей папки, пишет `report.json` туда же.

## Тесты

    pytest

Или с подробностями:

    pytest -v

## Формат входных данных

`scores.csv`:

    name,score,city
    Аня,90,Москва
    Боря,abc,Питер
    Вера,,Казань
    ,80,Тверь

Колонка `city` не используется в расчётах — она просто проходит через CSV.

## Формат вывода

`report.json`:

    {
      "per_person": {
        "Аня": {"best": 90.0, "average": 90.0},
        "Боря": {"best": null, "average": null}
      },
      "overall": {
        "good_count": 1,
        "bad_count": 2,
        "average": 90.0,
        "max": 90.0
      }
    }

## Правила валидации

| Ситуация | Считается |
|---|---|
| `name` пустой или отсутствует | плохая строка (`bad_count += 1`) |
| `score` пустой | плохая строка |
| `score` не число (`abc`) | плохая строка |
| `score < 0` или `score > 100` | плохая строка |
| `score == 0` или `score == 100` | хорошая строка (граница включительна) |
| несколько строк на одного человека | баллы накапливаются, не перезатираются |
| имя есть, но все баллы плохие | `best: null`, `average: null` |

## Лицензия

MIT
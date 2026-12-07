# === Stage 18: Аномальные значения ===
# Project: TeamRoster
import statistics
from typing import List, Dict, Any


def detect_anomalies(players: List[Dict[str, Any]], numeric_field: str) -> List[Dict[str, Any]]:
    """Выявляет аномальные значения числового поля игрока простым статистическим методом.

    Используется метод 1.5*IQR: значения ниже Q1 - 1.5*IQR или выше Q3 + 1.5*IQR
    считаются аномальными.
    """
    values = [p[numeric_field] for p in players if isinstance(p.get(numeric_field), (int, float))]

    if len(values) < 4:
        return []

    q1 = statistics.quantiles(values, n=4)[0]
    q3 = statistics.quantiles(values, n=4)[2]
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    anomalies = [
        {
            "name": p["name"],
            "position": p["position"],
            "field": numeric_field,
            "value": p[numeric_field],
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
        }
        for p in players
        if isinstance(p.get(numeric_field), (int, float))
        and (p[numeric_field] < lower_bound or p[numeric_field] > upper_bound)
    ]

    return anomalies


def detect_outliers(players: List[Dict[str, Any]], numeric_field: str) -> List[Dict[str, Any]]:
    """Выявляет выбросы числового поля игрока простым статистическим методом.

    Используется метод 3*IQR: значения ниже Q1 - 3*IQR или выше Q3 + 3*IQR
    считаются выбросами.
    """
    values = [p[numeric_field] for p in players if isinstance(p.get(numeric_field), (int, float))]

    if len(values) < 4:
        return []

    q1 = statistics.quantiles(values, n=4)[0]
    q3 = statistics.quantiles(values, n=4)[2]
    iqr = q3 - q1
    lower_bound = q1 - 3 * iqr
    upper_bound = q3 + 3 * iqr

    outliers = [
        {
            "name": p["name"],
            "position": p["position"],
            "field": numeric_field,
            "value": p[numeric_field],
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
        }
        for p in players
        if isinstance(p.get(numeric_field), (int, float))
        and (p[numeric_field] < lower_bound or p[numeric_field] > upper_bound)
    ]

    return outliers

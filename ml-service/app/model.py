import time
from typing import List, Tuple


MODEL_VERSION = "1.0.0"


def predict(features: List[float]) -> Tuple[float, float, str]:
    start = time.perf_counter()

    # Простая "модель" для итогового ДЗ:
    # считаем среднее значение признаков
    prediction = sum(features) / len(features)

    inference_time_ms = (time.perf_counter() - start) * 1000
    return prediction, inference_time_ms, MODEL_VERSION
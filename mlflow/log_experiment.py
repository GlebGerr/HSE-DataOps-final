import mlflow

mlflow.set_tracking_uri("http://localhost:5001")
mlflow.set_experiment("final-mlflow-experiment")

with mlflow.start_run():
    mlflow.log_param("model_type", "demo-average-model")
    mlflow.log_param("features_count", 4)

    mlflow.log_metric("prediction_example", 2.5)
    mlflow.log_metric("latency_ms", 0.15)

    with open("run_note.txt", "w", encoding="utf-8") as f:
        f.write("Тестовый запуск для итогового DataOps ДЗ")

    mlflow.log_artifact("run_note.txt")

print("Experiment logged successfully")
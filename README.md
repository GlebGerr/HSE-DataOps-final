# 🚀 Итоговый проект по DataOps

## 📌 Описание

В рамках проекта реализован полный DataOps pipeline для ML-сервиса, включающий разработку, деплой, мониторинг, управление экспериментами и версионирование данных.

Проект демонстрирует end-to-end подход к работе с ML в production-подобной среде.

---

# 🏗 Архитектура проекта

Система состоит из следующих компонентов:

* **ML Service (FastAPI)** — REST API для предсказаний
* **Kubernetes (Minikube)** — оркестрация контейнеров
* **Helm** — управление релизами
* **Prometheus + Grafana** — мониторинг
* **MLflow** — трекинг экспериментов
* **Apache Airflow** — оркестрация пайплайнов
* **LakeFS + MinIO** — версионирование данных
* **PostgreSQL** — хранение метаданных

---

# 📁 Структура проекта

```
HSE-DataOps-final/
├── ml-service/
├── helm/
├── monitoring/
├── mlflow/
├── airflow/
├── lakefs/
├── README.md
└── .gitignore
```

---

# 🚀 Запуск проекта

## 1. Kubernetes

```bash
minikube start --driver=docker

kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f ingress.yaml
```

Проверка:

```bash
kubectl get pods
kubectl get svc
kubectl get ingress
```

---

## 2. Helm

```bash
helm install ml-v1 ./helm/ml-service-chart
helm install ml-v2 ./helm/ml-service-chart --set ingress.enabled=false
```

Проверка:

```bash
helm list
kubectl get pods
```

---

## 3. ML Service

```bash
kubectl port-forward service/ml-service 8081:80
```

Проверка:

```bash
curl http://localhost:8081/health
```

---

## 4. Мониторинг

```bash
cd monitoring
docker compose up -d
```

Доступ:

* Grafana → http://localhost:3000
* Prometheus → http://localhost:9090

---

## 5. MLflow

```bash
cd mlflow
docker compose up -d
```

UI:

http://localhost:5001

Пример логирования:

```python
import mlflow

mlflow.set_tracking_uri("http://localhost:5001")
mlflow.set_experiment("final-experiment")

with mlflow.start_run():
    mlflow.log_param("model", "demo")
    mlflow.log_metric("accuracy", 0.9)
```

---

## 6. Airflow

```bash
cd airflow
docker compose up -d
```

UI:

http://localhost:8088

Логин:

```
admin / admin123
```

---

## 7. LakeFS

```bash
cd lakefs
docker compose up -d
```

UI:

* LakeFS → http://localhost:8009
* MinIO → http://localhost:9001

Создан repository:

```
demo-repo
```

---

# 📊 Мониторинг

Реализованы метрики:

* `ml_service_requests_total`
* `ml_service_request_latency_seconds`

Данные собираются через Prometheus и визуализируются в Grafana.

---

# 🧠 Реализованные возможности

## ML Service

* REST API (`/health`, `/predict`)
* обработка входных данных
* интеграция с Prometheus

## Kubernetes

* Deployment
* Service
* Ingress
* NetworkPolicy

## Helm

* параметризация конфигурации
* несколько релизов (v1, v2)

## Monitoring

* сбор и визуализация метрик

## MLflow

* логирование параметров и метрик
* управление экспериментами

## Airflow

* DAG pipeline
* управление задачами

## LakeFS

* versioning данных
* интеграция с MinIO

---

# 🔗 Demo

* ML Service → http://localhost:8081
* Grafana → http://localhost:3000
* Prometheus → http://localhost:9090
* MLflow → http://localhost:5001
* Airflow → http://localhost:8088
* LakeFS → http://localhost:8009

---

# 🛠 Стек технологий

* Docker
* Kubernetes (Minikube)
* Helm
* FastAPI
* Prometheus
* Grafana
* MLflow
* Apache Airflow
* LakeFS
* MinIO
* PostgreSQL

---

# ✅ Итог

В рамках проекта реализован полный DataOps pipeline:

* разработка и деплой ML-сервиса
* мониторинг и наблюдаемость
* управление ML-экспериментами
* оркестрация задач
* версионирование данных

---


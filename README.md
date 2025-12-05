# Blue-Green деплой ML-модели + CI/CD

## 1. Назначение

ML-сервис на FastAPI, завернутый в Docker, с двумя версиями модели:

- **Blue (v1.0.0)** — стабильная версия  
- **Green (v1.1.0)** — новая версия  

Переключение между версиями выполняется через **nginx** (Blue-Green deployment).  
CI/CD реализован через GitHub Actions (сборка и публикация Docker-образов).

---

## 2. Структура проекта

```
├── app/main.py
├── models/
│   ├── model_v1.pkl
│   └── model_v2.pkl
├── train_v1.py
├── train_v2.py
├── Dockerfile
├── requirements.txt
├── docker-compose.blue.yml
├── docker-compose.green.yml
├── docker-compose.nginx.yml
├── nginx.conf
└── .github/workflows/deploy.yml
```

---

## 3. API

### GET /health

```json
{
  "status": "ok",
  "version": "v1.1.0",
  "model_path": "/app/models/model_v2.pkl"
}
```

### POST /predict

Тело запроса:

```json
{"x":[1,2,3]}
```

Ответ:

```json
{
  "prediction": <число>,
  "model_version": "v1.0.0 или v1.1.0"
}
```

---

## 4. Локальный запуск

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8080
```

---

## 5. Docker

### Сборка образа

```bash
docker build -t ml-service:v1 .
```

### Запуск BLUE

```bash
docker compose -f docker-compose.blue.yml up --build
# http://localhost:8080/health
```

### Запуск GREEN

```bash
docker compose -f docker-compose.green.yml up --build
# http://localhost:8081/health
```

---

## 6. Blue-Green через nginx

Запуск:

```bash
docker compose -f docker-compose.nginx.yml up -d --build
```

nginx слушает:

```
http://localhost:8082
```

### Переключение версии

В `nginx.conf`:

```nginx
upstream ml_service {
    # BLUE
    # server ml-service-blue:8080;

    # GREEN
    server ml-service-green:8080;
}
```

Reload:

```bash
docker exec nginx-blue-green nginx -s reload
```

---

## 6.2. Проверка BLUE

```
GET http://localhost:8082/health
```

Ожидаемый ответ:

```json
{"version":"v1.0.0"}
```

---

## 6.3. Проверка GREEN

```
GET http://localhost:8082/health
```

Ожидаемый ответ:

```json
{"version":"v1.1.0"}
```

---


Secrets:
- `CLOUD_TOKEN`
- `MODEL_VERSION`



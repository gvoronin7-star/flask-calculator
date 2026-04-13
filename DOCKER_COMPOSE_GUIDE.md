# 🐳 Docker Compose Руководство для Flask Calculator

Полное руководство по развёртыванию Flask-калькулятора с мониторингом через Docker Compose.

---

## 📋 Содержание

- [Архитектура](#-архитектура)
- [Сервисы](#-сервисы)
- [Быстрый старт](#-быстрый-старт)
- [Управление](#-управление)
- [API Endpoints](#-api-endpoints)
- [Мониторинг](#-мониторинг)
- [Troubleshooting](#-troubleshooting)

---

## 🏗️ Архитектура

```
┌─────────────────────────────────────────────────────────────┐
│              Docker Compose Network                          │
│                                                              │
│  ┌──────────────┐    ┌──────────────┐                       │
│  │   Frontend   │◄──►│   Backend    │                      │
│  │  (Monitor)   │    │   (Flask)    │                      │
│  │  Port: 8080  │    │  Port: 5000  │                      │
│  └──────┬───────┘    └──────┬───────┘                      │
│         │                   │                                │
│         ▼                   ▼                                │
│  ┌──────────────────────────────────┐                       │
│  │         Redis (Cache)            │                       │
│  │         Port: 6379               │                       │
│  └──────────────────────────────────┘                       │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔧 Сервисы

### 1. Backend (Flask API)

| Параметр | Значение |
|----------|----------|
| **Порт** | 5000 |
| **Изображение** | flask-calculator |
| **Зависимости** | Redis |
| **Переменные** | FLASK_ENV, REDIS_HOST, REDIS_PORT |

**Эндпоинты:**
- `GET /api/health` — проверка здоровья
- `POST /api/calculate` — вычисление
- `GET /api/history` — история (последние 20 записей)
- `GET /api/stats` — статистика

### 2. Frontend (Monitor Dashboard)

| Параметр | Значение |
|----------|----------|
| **Порт** | 8080 |
| **Изображение** | flask-calculator-monitor |
| **Зависимости** | Backend, Redis |
| **Переменные** | BACKEND_URL, REDIS_HOST |

**Функции:**
- 📊 Live статистика в реальном времени
- 📈 График распределения операций
- 📝 История вычислений (последние 50)
- 🧮 Встроенный калькулятор
- 🔴 Health check сервисов

### 3. Redis (Cache & History)

| Параметр | Значение |
|----------|----------|
| **Изображение** | redis:7-alpine |
| **Порт** | 6379 |
| **Хранение** | Volumes (redis-data) |
| **Команда** | redis-server --appendonly yes |

**Ключи Redis:**
- `calculation_history` — список истории (LPOP/RANGE)
- `stats:total_calculations` — общее число вычислений
- `stats:total_errors` — общее число ошибок
- `sstats:operations:*` — счётчики по типам операций

---

## 🚀 Быстрый старт

### Шаг 1: Запуск всех сервисов

```bash
docker compose up -d
```

**Ожидаемый вывод:**
```
Pulling redis (redis:7-alpine)... done
Building backend... done
Building frontend... done
Starting calculator-redis    ... done
Starting calculator-backend  ... done
Starting calculator-monitor  ... done
```

### Шаг 2: Проверка статуса

```bash
docker compose ps
```

**Ожидаемый статус:**
```
NAME                STATUS
calculator-backend  Up (healthy)
calculator-monitor  Up
calculator-redis    Up (healthy)
```

### Шаг 3: Доступ к сервисам

| Сервис | URL |
|--------|-----|
| **Backend API** | http://localhost:5000 |
| **Monitor Dashboard** | http://localhost:8080 |
| **Redis** | localhost:6379 |

---

## 🎛️ Управление

### Просмотр логов

```bash
# Все логи
docker compose logs -f

# Конкретный сервис
docker compose logs -f backend
docker compose logs -f frontend
docker compose logs -f redis
```

### Перезапуск сервисов

```bash
# Перезапуск конкретного сервиса
docker compose restart backend

# Перезапуск всех сервисов
docker compose restart
```

### Остановка

```bash
docker compose down
```

### Остановка с очисткой данных

```bash
docker compose down --volumes
```

### Обновление образов

```bash
docker compose pull
docker compose up -d
```

---

## 📡 API Endpoints

### Backend API (Port 5000)

#### Вычисление
```bash
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"expression": "2 + 2 * 2"}'
```

#### История
```bash
curl http://localhost:5000/api/history
```

#### Статистика
```bash
curl http://localhost:5000/api/stats
```

### Monitor API (Port 8080)

#### Health Check
```bash
curl http://localhost:8080/api/backend-health
```

#### Redis Status
```bash
curl http://localhost:8080/api/redis-status
```

#### Прокси вычисления
```bash
curl -X POST http://localhost:8080/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"expression": "100 + 50"}'
```

---

## 📊 Мониторинг

### Через Monitor Dashboard

Откройте: **http://localhost:8080**

**Что отображается:**
- ✅ Статус Backend и Redis
- 📈 Всего вычислений и ошибок
- 🎯 Процент успешных операций
- 📊 Распределение по типам операций
- 📝 Live история (обновление каждые 5 сек)
- 🧮 Встроенный калькулятор

### Через Redis CLI

```bash
# Подключение к Redis в контейнере
docker exec -it calculator-redis redis-cli

# Просмотр истории
LRANGE calculation_history 0 9

# Статистика
GET stats:total_calculations
GET stats:total_errors

# Счётчики операций
GET sstats:operations:addition
GET sstats:operations:multiplication
```

### Метрики через API

```bash
# Статистика
curl http://localhost:8080/api/stats | jq

# Пример ответа:
{
  "success": true,
  "stats": {
    "total_calculations": 150,
    "total_errors": 5
  },
  "operations": {
    "addition": 50,
    "multiplication": 30,
    "percentage": 20
  },
  "success_rate": 96.77
}
```

---

## 🐛 Troubleshooting

### Проблема: Сервисы не запускаются

**Диагностика:**
```bash
docker compose config
docker compose logs backend
```

**Решение:**
```bash
# Очистка
docker compose down --volumes
docker builder prune -a

# Пересборка
docker compose build --no-cache
docker compose up -d
```

---

### Проблема: Backend не подключается к Redis

**Диагностика:**
```bash
docker compose logs backend
# Ошибка: Redis не доступен
```

**Решение:**
1. Проверьте, что Redis запущен:
   ```bash
   docker compose ps redis
   ```

2. Проверьте сеть:
   ```bash
   docker exec calculator-backend ping redis
   ```

3. Перезапустите сервисы:
   ```bash
   docker compose restart backend redis
   ```

---

### Проблема: Monitor не показывает данные

**Диагностика:**
```bash
docker compose logs frontend
```

**Решение:**
1. Проверьте подключение к Backend:
   ```bash
   curl http://localhost:8080/api/backend-health
   ```

2. Проверьте подключение к Redis:
   ```bash
   curl http://localhost:8080/api/redis-status
   ```

3. Обновите страницу (F5) или подождите 5 сек (автообновление)

---

### Проблема: История не сохраняется

**Диагностика:**
```bash
docker exec -it calculator-redis redis-cli
LRANGE calculation_history 0 9
```

**Решение:**
1. Проверьте, что Redis принимает данные:
   ```bash
   docker exec calculator-redis redis-cli SET test "value"
   docker exec calculator-redis redis-cli GET test
   ```

2. Проверьте логи Backend на ошибки Redis

---

### Проблема: Port уже занят

**Решение:**
```bash
# Измените порт в docker-compose.yml
ports:
  - "8081:8080"  # Вместо 8080
```

---

## 📝 Структура проекта

```
flask_calculator/
├── docker-compose.yml          # Конфигурация Compose
├── Dockerfile                  # Backend образ
├── requirements.txt            # Зависимости Backend
├── app.py                      # Backend Flask приложение
├── common.py                   # Логика + Redis интеграция
├── templates/
│   └── index.html             # Основной калькулятор
├── static/
│   ├── style.css
│   └── script.js
│
└── monitor/                    # Frontend Monitor
    ├── Dockerfile
    ├── requirements.txt
    ├── app.py
    ├── templates/
    │   └── index.html
    └── static/
        ├── style.css
        └── script.js
```

---

## 🎯 Сценарии использования

### Сценарий 1: Разработка и тестирование

```bash
# Запуск в режиме разработки
docker compose up

# Измените код и пересоберите
docker compose build backend
docker compose up -d --build
```

### Сценарий 2: Продакшен

```bash
# Запуск в фоне
docker compose up -d

# Настройка автозапуска
docker update --restart=always calculator-backend
docker update --restart=always calculator-monitor
docker update --restart=always calculator-redis
```

### Сценарий 3: Бэкап и восстановление

**Бэкап Redis:**
```bash
docker exec calculator-redis redis-cli BGSAVE
docker cp calculator-redis:/data/dump.rdb ./backup.rdb
```

**Восстановление:**
```bash
docker cp ./backup.rdb calculator-redis:/data/dump.rdb
docker restart calculator-redis
```

---

## 📚 Дополнительные ресурсы

- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Redis Documentation](https://redis.io/documentation)

---

**Версия:** 1.0  
**Последнее обновление:** 2024  
**Docker Compose версия:** 2.0+

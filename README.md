# 🧮 Flask Калькулятор

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0%2B-green.svg)](https://flask.palletsprojects.com/)
[![Docker](https://img.shields.io/badge/Docker-ready-blue.svg)](https://www.docker.com/)
[![Docker Compose](https://img.shields.io/badge/Compose-supported-green.svg)](DOCKER_COMPOSE_GUIDE.md)
[![Tests](https://img.shields.io/badge/Tests-37-passing-brightgreen.svg)](#тестирование)

Современное веб-приложение калькулятора на Flask с REST API, поддержкой Docker Compose и полным тестовым покрытием.

---

## 📋 Содержание

- [Особенности](#-особенности)
- [Быстрый старт](#-быстрый-старт)
- [Документация](#-документация)
- [Установка и запуск](#-установка-и-запуск)
- [REST API](#-rest-api)
- [Тестирование](#-тестирование)
- [Структура проекта](#-структура-проекта)
- [Troubleshooting](#-troubleshooting)

---

## ✨ Особенности

### Функциональные
- 🎯 **Базовые операции** — сложение, вычитание, умножение, деление
- 🔢 **Расширенные функции** — корень, степень, проценты, скобки
- ⌨️ **Поддержка клавиатуры** — полный ввод с клавиатуры
- 🌐 **REST API** — интеграция с внешними системами
- 📊 **Monitor Dashboard** — мониторинг в реальном времени

### Технические
- 🐳 **Docker-контейнеризация** — готовый образ для продакшена
- 🔄 **Docker Compose** — многоконтейнерная архитектура (Backend + Frontend + Redis)
- ✅ **37 автоматических тестов** — полное покрытие критической логики
- 🔒 **Безопасные вычисления** — валидация и санитизация входных данных
- 📱 **Адаптивный дизайн** — работа на desktop и mobile устройствах

---

## 🚀 Быстрый старт

### Минимальные требования

| Компонент | Минимальная версия | Проверка |
|-----------|-------------------|----------|
| Python | 3.11+ | `python --version` |
| pip | 20.0+ | `pip --version` |
| Docker (опционально) | 20.0+ | `docker --version` |

### Мгновенный запуск

**Windows:**
```powershell
.\start.ps1
```

**Linux/macOS:**
```bash
chmod +x start.sh && ./start.sh
```

**Откройте:** http://localhost:5000

### Запуск через Docker Compose (рекомендуется)

```bash
docker compose up -d
```

**Доступ:**
- Калькулятор: http://localhost:5000
- Monitor Dashboard: http://localhost:8080

---

## 📚 Документация

| Документ | Описание |
|----------|----------|
| [DOCKER_COMPOSE_GUIDE.md](DOCKER_COMPOSE_GUIDE.md) | Полное руководство по Docker Compose |
| [DOCKER_GUIDE.md](DOCKER_GUIDE.md) | Руководство по Docker |
| [CHANGELOG.md](CHANGELOG.md) | История версий |
| [COMPARISON.md](COMPARISON.md) | Сравнение версий |

---

## 🔧 Установка и запуск

### Локальный запуск

```bash
# Создание виртуального окружения
python -m venv venv

# Активация
# Windows:
.\venv\Scripts\Activate.ps1
# Linux/macOS:
source venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt

# Запуск
python app.py
```

### Запуск через Docker

```bash
# Сборка
docker build -t flask-calculator .

# Запуск
docker run -p 5000:5000 flask-calculator
```

### Запуск через Docker Compose

```bash
# Запуск всех сервисов
docker compose up -d

# Просмотр логов
docker compose logs -f

# Остановка
docker compose down
```

---

## 📡 REST API

### Вычисление выражения

**POST** `/api/calculate`

**Request:**
```json
{
  "expression": "2 + 2 * 2"
}
```

**Response (успех):**
```json
{
  "success": true,
  "result": "6",
  "expression": "2 + 2 * 2"
}
```

### Поддерживаемые операции

| Операция | Синтаксис | Пример | Результат |
|----------|-----------|--------|-----------|
| Сложение | `+` | `2 + 3` | `5` |
| Вычитание | `-` | `5 - 2` | `3` |
| Умножение | `*` | `4 * 5` | `20` |
| Деление | `/` | `10 / 2` | `5` |
| Степень | `^` | `2 ^ 3` | `8` |
| Квадратный корень | `sqrt()` | `sqrt(16)` | `4` |
| Процент | `%` | `200 + 15 %` | `230` |
| Скобки | `()` | `(2 + 3) * 4` | `20` |

---

## 🧪 Тестирование

```bash
python test_app.py
```

**Ожидаемый результат:**
```
Ran 37 tests in 0.061s
OK
```

### Покрытие тестами

- ✅ 24 теста логики вычислений
- ✅ 13 тестов REST API
- ✅ Покрытие процентов, скобок, ошибок

---

## 📁 Структура проекта

```
flask-calculator/
├── app.py                    # Flask Backend
├── common.py                 # Общая логика + Redis
├── test_app.py               # Тесты (37 тестов)
├── requirements.txt          # Зависимости
├── Dockerfile               # Docker образ
├── docker-compose.yml       # Docker Compose
├── start.ps1 / start.sh     # Скрипты запуска
│
├── monitor/                  # Frontend Monitor
│   ├── app.py
│   ├── Dockerfile
│   ├── templates/
│   └── static/
│
├── templates/               # Шаблоны
│   └── index.html
│
├── static/                  # Статика
│   ├── style.css
│   └── script.js
│
└── Документация/
    ├── README.md
    ├── DOCKER_COMPOSE_GUIDE.md
    ├── DOCKER_GUIDE.md
    └── CHANGELOG.md
```

---

## 🐛 Troubleshooting

### Port 5000 занят
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/macOS
lsof -ti:5000 | xargs kill -9
```

### Docker Compose не запускается
```bash
docker compose down --volumes
docker compose build --no-cache
docker compose up -d
```

---

## 📄 Лицензия

Проект создан для демонстрационных и учебных целей.

---

**Версия:** 1.0  
**Последнее обновление:** 2024  
**Поддерживаемые платформы:** Windows, Linux, macOS


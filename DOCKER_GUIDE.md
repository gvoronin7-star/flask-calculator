# 🐳 Руководство пользователя Docker для Flask-калькулятора

Полное руководство по использованию Docker с Flask-калькулятором: от базового запуска до продакшен-развёртывания.

---

## 📋 Содержание

- [Предварительные требования](#-предварительные-требования)
- [Быстрый старт](#-быстрый-старт)
- [Сборка образа](#-сборка-образа)
- [Запуск контейнера](#-запуск-контейнера)
- [Управление контейнером](#-управление-контейнером)
- [Сетевая конфигурация](#-сетевая-конфигурация)
- [Точки монтирования (Volumes)](#-точки-монтирования-volumes)
- [Окружение (Environment Variables)](#-окружение-environment-variables)
- [Отладка и логи](#-отладка-и-логи)
- [Продакшен-развёртывание](#-продакшен-развёртывание)
- [Оптимизация образа](#-оптимизация-образа)
- [Troubleshooting](#-troubleshooting)
- [FAQ](#-faq)

---

## ✅ Предварительные требования

### Установленное ПО

| Компонент | Минимальная версия | Проверка |
|-----------|-------------------|----------|
| Docker | 20.0+ | `docker --version` |
| Docker Compose (опционально) | 2.0+ | `docker compose version` |

### Проверка установки

```bash
# Проверка Docker
docker --version
# Ожидаемый вывод: Docker version 20.10.0+

# Проверка Docker Engine
docker info
# Проверьте, что в выводе есть "Server Version"
```

### Системные требования

- **ОС:** Windows 10/11, macOS 10.15+, Linux (Ubuntu 18.04+, CentOS 7+)
- **RAM:** Минимум 2 GB
- **Диск:** Минимум 500 MB свободного места

---

## 🚀 Быстрый старт

### 5 минут до рабочего приложения

**Шаг 1: Сборка образа**
```bash
docker build -t flask-calculator .
```

**Шаг 2: Запуск контейнера**
```bash
docker run -p 5000:5000 --name calculator flask-calculator
```

**Шаг 3: Откройте браузер**
```
http://localhost:5000
```

**Готово!** 🎉 Калькулятор работает в Docker-контейнере.

---

## 🔨 Сборка образа

### Базовая сборка

```bash
docker build -t flask-calculator .
```

**Параметры:**
- `-t flask-calculator` — тег (имя) образа
- `.` — контекст сборки (текущая директория)

### Сборка с конкретным Dockerfile

```bash
docker build -f Dockerfile.prod -t flask-calculator:prod .
```

### Сборка без кэша

```bash
docker build --no-cache -t flask-calculator .
```

### Сборка с verbose выводом

```bash
docker build --progress=plain -t flask-calculator .
```

---

### Понимание Dockerfile

```dockerfile
# Базовый образ с Python 3.11
FROM python:3.11-slim

# Рабочая директория внутри контейнера
WORKDIR /app

# Копирование и установка зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копирование кода приложения
COPY . .

# Переменные окружения
ENV FLASK_APP=app.py
ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

# Порт приложения
EXPOSE 5000

# Команда запуска с gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
```

**Этапы сборки:**

| Этап | Описание | Размер |
|------|----------|--------|
| `FROM python:3.11-slim` | Базовый образ Alpine-подобный | ~100 MB |
| `pip install` | Установка Flask, gunicorn | +50 MB |
| `COPY . .` | Копирование кода приложения | +5 MB |
| **Итого** | **Готовый образ** | **~155 MB** |

---

## 🏃 Запуск контейнера

### Базовый запуск

```bash
docker run -p 5000:5000 --name calculator flask-calculator
```

**Параметры:**
- `-p 5000:5000` — маппинг портов (хост:контейнер)
- `--name calculator` — имя контейнера

### Запуск в фоновом режиме (detached)

```bash
docker run -d -p 5000:5000 --name calculator flask-calculator
```

**Параметр `-d`:** Запуск в фоне, терминал не блокируется

### Запуск с автоматическим перезапуском

```bash
docker run -d -p 5000:5000 --name calculator --restart unless-stopped flask-calculator
```

**Параметры `--restart`:**
- `no` — не перезапускать (по умолчанию)
- `on-failure` — перезапуск при ошибке
- `always` — всегда перезапускать
- `unless-stopped` — перезапускать, если не остановлен вручную

### Запуск с ограничением ресурсов

```bash
docker run -d -p 5000:5000 --name calculator \
  --memory="512m" \
  --cpus="1.0" \
  flask-calculator
```

**Параметры ресурсов:**
- `--memory` — лимит RAM (512 MB)
- `--cpus` — лимит CPU ядер

---

## 🎛️ Управление контейнером

### Статус контейнеров

```bash
# Все контейнеры
docker ps -a

# Только запущенные
docker ps

# Статус конкретного контейнера
docker ps --filter "name=calculator"
```

### Остановка контейнера

```bash
docker stop calculator
```

**Таймаут:** 10 секунд на graceful shutdown

### Запуск остановленного контейнера

```bash
docker start calculator
```

### Перезапуск контейнера

```bash
docker restart calculator
```

### Пауза и возобновление

```bash
# Пауза (приостановка)
docker pause calculator

# Возобновление
docker unpause calculator
```

### Удаление контейнера

```bash
# Остановить и удалить
docker rm -f calculator

# Только если остановлен
docker rm calculator
```

### Просмотр информации о контейнере

```bash
docker inspect calculator
```

### Статистика использования ресурсов

```bash
docker stats calculator
```

---

## 🌐 Сетевая конфигурация

### Маппинг портов

**Базовый маппинг:**
```bash
docker run -p 5000:5000 flask-calculator
```
- `5000` (слева) — порт на хосте
- `5000` (справа) — порт в контейнере

**Маппинг на конкретный интерфейс:**
```bash
docker run -p 127.0.0.1:5000:5000 flask-calculator
```
Только localhost доступен (безопаснее)

**Маппинг нескольких портов:**
```bash
docker run -p 5000:5000 -p 5001:5000 flask-calculator
```

**Динамический порт (выбирается Docker):**
```bash
docker run -p 5000 flask-calculator
docker port calculator
# Вывод: 5000/tcp -> 0.0.0.0:49153
```

### Сетевые режимы

**Bridge (по умолчанию):**
```bash
docker run --network bridge flask-calculator
```

**Host (порт хоста напрямую):**
```bash
docker run --network host flask-calculator
```
Порт 5000 доступен напрямую на хосте (без маппинга)

**None (без сети):**
```bash
docker run --network none flask-calculator
```
Контейнер без сетевого доступа

---

## 📂 Точки монтирования (Volumes)

### Монтирование кода для разработки

```bash
docker run -d -p 5000:5000 \
  -v $(pwd):/app \
  --name calculator \
  flask-calculator
```

**Параметры:**
- `-v $(pwd):/app` — монтирование текущей директории в `/app` контейнера
- Изменения в коде видны без пересборки

**Windows PowerShell:**
```powershell
docker run -d -p 5000:5000 `
  -v ${PWD}:/app `
  --name calculator `
  flask-calculator
```

### Монтирование томов для логов

```bash
docker run -d -p 5000:5000 \
  -v calculator-logs:/var/log/calculator \
  --name calculator \
  flask-calculator
```

### Именованные тома

```bash
# Создание тома
docker volume create calculator-data

# Использование тома
docker run -d -p 5000:5000 \
  -v calculator-data:/app/data \
  --name calculator \
  flask-calculator
```

**Список томов:**
```bash
docker volume ls
```

**Удаление тома:**
```bash
docker volume rm calculator-data
```

---

## 🔧 Окружение (Environment Variables)

### Передача переменных окружения

**Один параметр:**
```bash
docker run -d -p 5000:5000 \
  -e FLASK_ENV=development \
  --name calculator \
  flask-calculator
```

**Несколько параметров:**
```bash
docker run -d -p 5000:5000 \
  -e FLASK_ENV=production \
  -e PYTHONUNBUFFERED=1 \
  -e PORT=5000 \
  --name calculator \
  flask-calculator
```

### Из файла .env

**Создайте `.env`:**
```env
FLASK_ENV=production
PYTHONUNBUFFERED=1
SECRET_KEY=your-secret-key
```

**Запуск с `.env`:**
```bash
docker run -d -p 5000:5000 \
  --env-file .env \
  --name calculator \
  flask-calculator
```

### Просмотр переменных в контейнере

```bash
docker exec calculator env
```

---

## 🔍 Отладка и логи

### Просмотр логов

```bash
# Все логи
docker logs calculator

# Последние 100 строк
docker logs --tail 100 calculator

# В реальном времени (follow)
docker logs -f calculator

# С метками времени
docker logs -t calculator

# Комбинированный вариант
docker logs -f --tail 50 -t calculator
```

### Выполнение команд в контейнере

```bash
# Bash shell (если доступен)
docker exec -it calculator bash

# Sh shell
docker exec -it calculator sh

# Конкретная команда
docker exec calculator python --version

# Проверка процессов
docker exec calculator ps aux

# Просмотр сетевых подключений
docker exec calculator netstat -tulpn
```

### Взаимодействие с приложением

```bash
# Проверка health endpoint
docker exec calculator curl http://localhost:5000/api/health

# Логи приложения в реальном времени
docker exec calculator tail -f /app/logs/app.log
```

### Копирование файлов

**Из контейнера на хост:**
```bash
docker cp calculator:/app/logs/app.log ./app.log
```

**С хоста в контейнер:**
```bash
docker cp config.yaml calculator:/app/config.yaml
```

---

## 🚢 Продакшен-развёртывание

### Использование Docker Compose

**Создайте `docker-compose.yml`:**
```yaml
version: '3.8'

services:
  calculator:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - PYTHONUNBUFFERED=1
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/api/health"]
      interval: 30s
      timeout: 10s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 512M
```

**Запуск:**
```bash
# Сборка и запуск
docker compose up -d

# Просмотр логов
docker compose logs -f

# Остановка
docker compose down

# Полная очистка
docker compose down --volumes --remove-orphans
```

### Развёртывание на сервере

**1. Подготовка сервера:**
```bash
# Установка Docker (Ubuntu/Debian)
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Добавление пользователя в группу docker
sudo usermod -aG docker $USER
```

**2. Копирование кода:**
```bash
# Через Git
git clone <repository-url>
cd flask-calculator

# Или через SCP
scp -r ./ user@server:/path/to/app
```

**3. Сборка и запуск:**
```bash
docker build -t flask-calculator:prod .
docker run -d -p 5000:5000 \
  --name calculator \
  --restart unless-stopped \
  flask-calculator:prod
```

**4. Настройка reverse proxy (опционально):**

**Nginx конфигурация:**
```nginx
server {
    listen 80;
    server_name calculator.example.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## 📉 Оптимизация образа

### Снижение размера образа

**Использование multi-stage build:**

Создайте `Dockerfile.optimized`:
```dockerfile
# Build stage
FROM python:3.11-slim as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Production stage
FROM python:3.11-slim

WORKDIR /app

# Копирование только установленных пакетов
COPY --from=builder /root/.local /root/.local
COPY . .

# Настройка PATH
ENV PATH=/root/.local/bin:$PATH

ENV FLASK_APP=app.py
ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
```

**Сборка:**
```bash
docker build -f Dockerfile.optimized -t flask-calculator:optimized .
```

**Результат:**
- Обычный образ: ~155 MB
- Оптимизированный: ~120 MB (экономия ~23%)

### Уменьшение количества слоёв

**Объединение RUN команд:**
```dockerfile
# Плохо (3 слоя)
RUN apt-get update
RUN apt-get install -y curl
RUN apt-get clean

# Хорошо (1 слой)
RUN apt-get update && \
    apt-get install -y curl && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*
```

### Использование .dockerignore

**Содержимое `.dockerignore`:**
```
__pycache__/
*.pyc
*.pyo
*.pyd
.env
.venv/
venv/
.git/
*.md
.DS_Store
*.log
.pytest_cache/
.coverage
htmlcov/
.vscode/
.idea/
```

**Результат:**
- Ускорение сборки
- Меньший размер контекста

---

## 🐛 Troubleshooting

### Проблема: `Cannot connect to the Docker daemon`

**Симптомы:**
```
error during connect: Get "http://localhost/v1.24/...": 
connectex: No connection could be made...
```

**Решение:**
```bash
# Проверка статуса Docker
docker info

# Перезапуск Docker (Windows)
Restart-Service com.docker.service

# Перезапуск Docker (Linux)
sudo systemctl restart docker
```

---

### Проблема: `Port already in use`

**Симптомы:**
```
Error starting userland proxy: listen tcp4 0.0.0.0:5000: bind: address already in use
```

**Решение 1: Освободить порт**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/macOS
lsof -ti:5000 | xargs kill -9
```

**Решение 2: Использовать другой порт**
```bash
docker run -d -p 8080:5000 --name calculator flask-calculator
```

---

### Проблема: `Container exits immediately`

**Симптомы:**
```
docker ps -a
# Контейнер в статусе Exited
```

**Решение 1: Проверка логов**
```bash
docker logs calculator
```

**Решение 2: Запуск с интерактивным режимом**
```bash
docker run -it --entrypoint /bin/bash flask-calculator
```

**Решение 3: Проверка CMD**
```dockerfile
# Убедитесь, что CMD корректен
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
```

---

### Проблема: `Module not found` в контейнере

**Симптомы:**
```
ModuleNotFoundError: No module named 'flask'
```

**Решение:**
```bash
# Пересборка образа
docker build --no-cache -t flask-calculator .

# Проверка requirements.txt
cat requirements.txt

# Ручная установка в контейнере
docker exec calculator pip install flask
```

---

### Проблема: `Permission denied` при монтировании volumes

**Симптомы:**
```
error mounting: permission denied
```

**Решение (Linux):**
```bash
# Изменение прав
sudo chown -R $USER:$USER /path/to/app

# Или отключение SELinux (временно)
setenforce 0
```

---

### Проблема: Высокое использование памяти

**Диагностика:**
```bash
docker stats calculator
```

**Решение:**
```bash
# Ограничение памяти
docker run -d -p 5000:5000 \
  --memory="256m" \
  --memory-swap="256m" \
  --name calculator \
  flask-calculator
```

---

## ❓ FAQ

### Q: Как обновить контейнер без простоя?

**A:** Используйте `docker-compose` с rolling updates:
```bash
docker compose up -d --build
```

Или zero-downtime deployment:
```bash
# Запуск нового контейнера
docker run -d -p 5001:5000 --name calculator-v2 flask-calculator

# Переключение трафика
docker stop calculator

# Удаление старого
docker rm calculator

# Переключение порта
docker rename calculator-v2 calculator
docker update --publish-add=5000:5000 calculator
```

---

### Q: Как сделать бэкап данных контейнера?

**A:** Используйте тома и `docker cp`:
```bash
# Бэкап тома
docker run --rm -v calculator-data:/data -v $(pwd):/backup alpine \
  tar czf /backup/backup.tar.gz -C /data .

# Восстановление
docker run --rm -v calculator-data:/data -v $(pwd):/backup alpine \
  tar xzf /backup/backup.tar.gz -C /data
```

---

### Q: Как настроить HTTPS?

**A:** Используйте reverse proxy (nginx/caddy) или Let's Encrypt:

**Пример с nginx:**
```nginx
server {
    listen 443 ssl;
    server_name calculator.example.com;

    ssl_certificate /etc/letsencrypt/live/calculator.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/calculator.example.com/privkey.pem;

    location / {
        proxy_pass http://localhost:5000;
    }
}
```

---

### Q: Как масштабировать приложение?

**A:** Используйте Docker Swarm или Kubernetes:

**Docker Swarm:**
```bash
# Инициализация кластера
docker swarm init

# Развёртывание сервиса (3 реплики)
docker service create --name calculator \
  --replicas 3 \
  -p 5000:5000 \
  flask-calculator
```

---

### Q: Как проверить безопасность образа?

**A:** Используйте сканеры уязвимостей:

**Trivy:**
```bash
trivy image flask-calculator
```

**Docker Scout:**
```bash
docker scout cve flask-calculator
```

---

## 📚 Дополнительные ресурсы

- [Официальная документация Docker](https://docs.docker.com/)
- [Docker Best Practices](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/)
- [Gunicorn Documentation](https://docs.gunicorn.org/)
- [Flask Deployment Options](https://flask.palletsprojects.com/en/3.0.x/deploying/)

---

## 📝 Changelog Docker-инструкций

### v1.0 (Текущая версия)

- ✅ Базовая сборка и запуск
- ✅ Управление контейнерами
- ✅ Сетевая конфигурация
- ✅ Volumes и окружение
- ✅ Продакшен-развёртывание
- ✅ Оптимизация образов
- ✅ Troubleshooting guide

---

**Версия документа:** 1.0  
**Последнее обновление:** 2024  
**Поддерживается:** Docker 20.0+

# 📤 Инструкция по загрузке в GitHub

## 🚀 Быстрый старт

### Шаг 1: Создать репозиторий на GitHub

1. Перейдите на https://github.com/new
2. Введите имя репозитория (например, `flask-calculator`)
3. Выберите видимость (Public/Private)
4. **НЕ** инициализируйте README, .gitignore или license
5. Нажмите "Create repository"

### Шаг 2: Инициализировать Git в проекте

```powershell
# Находимся в корне проекта
cd C:\path\to\flask_calculator

# Инициализация Git
git init

# Добавление всех файлов
git add .

# Первый коммит
git commit -m "Initial commit: Flask Calculator с Docker Compose"
```

### Шаг 3: Связать с GitHub

```powershell
# Добавить удалённый репозиторий
git remote add origin https://github.com/YOUR_USERNAME/flask-calculator.git

# Проверить связь
git remote -v
```

### Шаг 4: Загрузить на GitHub

```powershell
# Загрузить код
git push -u origin main

# Или если ветка называется master
git push -u origin master
```

---

## 📁 Что будет загружено

### Основные файлы
- ✅ `app.py` — Backend Flask
- ✅ `common.py` — Логика вычислений
- ✅ `test_app.py` — 37 тестов
- ✅ `requirements.txt` — Зависимости

### Docker
- ✅ `Dockerfile` — Образ Backend
- ✅ `docker-compose.yml` — Multi-service
- ✅ `monitor/Dockerfile` — Образ Monitor

### Документация
- ✅ `README.md` — Основная документация
- ✅ `DOCKER_COMPOSE_GUIDE.md` — Docker Compose руководство
- ✅ `DOCKER_GUIDE.md` — Docker руководство
- ✅ `CHANGELOG.md` — История версий
- ✅ `CONTRIBUTING.md` — Руководство для контрибьюторов
- ✅ `CODE_OF_CONDUCT.md` — Кодекс поведения
- ✅ `SECURITY.md` — Политика безопасности
- ✅ `LICENSE` — MIT License

### GitHub Configuration
- ✅ `.github/ISSUE_TEMPLATE/` — Шаблоны Issues
- ✅ `.github/workflows/` — GitHub Actions
- ✅ `.github/PULL_REQUEST_TEMPLATE.md` — Шаблоны PR
- ✅ `CODEOWNERS` — Владельцы файлов

### Исключено (.gitignore)
- ❌ `venv/` — Виртуальное окружение
- ❌ `__pycache__/` — Кэш Python
- ❌ `*.log` — Логи
- ❌ `.env` — Переменные окружения
- ❌ `instance/` — Flask instance

---

## 🔧 Настройка после загрузки

### Включить GitHub Actions

1. Перейдите в репозиторий → Settings → Actions → General
2. Разрешить все действия GitHub Actions

### Добавить секреты (для Docker Hub)

Если хотите автоматически публиковать Docker образы:

1. Settings → Secrets and variables → Actions
2. New repository secret:
   - `DOCKER_USERNAME` — ваше имя на Docker Hub
   - `DOCKER_PASSWORD` — токен доступа

### Настроить Branch Protection

1. Settings → Branches → Add rule
2. Protect `main` ветку:
   - ✅ Require pull request reviews
   - ✅ Require status checks to pass
   - ✅ Include administrators

---

## 📋 Проверка после загрузки

### 1. Проверить структуру

```bash
# Перейдите в репозиторий на GitHub
# Проверьте наличие всех файлов и папок
```

### 2. Проверить GitHub Actions

1. Перейдите в вкладку "Actions"
2. Проверьте, что workflow запущены
3. Убедитесь, что все тесты прошли (зелёная галочка)

### 3. Проверить README

- Откройте главную страницу репозитория
- Убедитесь, что README отобразился корректно
- Проверьте ссылки на документацию

---

## 🐛 Возможные проблемы

### Проблема: `Permission denied`

**Решение:**
```powershell
# Настройте SSH ключ
ssh-keygen -t ed25519 -C "your_email@example.com"
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Скопируйте публичный ключ
cat ~/.ssh/id_ed25519.pub

# Добавьте в GitHub: Settings → SSH and GPG keys
```

### Проблема: `Authentication failed`

**Решение:**
```powershell
# Используйте Personal Access Token вместо пароля
# GitHub: Settings → Developer settings → Personal access tokens
# Скопируйте токен и используйте при пуше
```

### Проблема: `File too large`

**Решение:**
```powershell
# Удалите большие файлы из истории
git filter-branch --force --index-filter \
  'git rm --cached --ignore-unmatch PATH_TO_LARGE_FILE' \
  --prune-empty --tag-name-filter cat -- --all
```

---

## 🎯 Следующие шаги

### 1. Добавить описание репозитория

```
Веб-приложение калькулятора на Flask с Docker Compose и мониторингом
```

### 2. Добавить темы (topics)

- `flask`
- `docker`
- `docker-compose`
- `calculator`
- `web-application`
- `python`
- `redis`

### 3. Создать первый release

1. Releases → Draft a new release
2. Tag version: `v1.0.0`
3. Release title: `Initial Release`
4. Описание: основные функции проекта

### 4. Включить Issues

- Settings → Features → Issues ✅

### 5. Добавить Projects (опционально)

- Projects → New project
- Kanban board для управления задачами

---

## 📞 Поддержка

При возникновении проблем:

1. Откройте issue в репозитории
2. Опишите проблему подробно
3. Укажите версию Python, Docker, OS

---

**Готово!** 🎉

Ваш проект загружен в GitHub и готов к использованию!
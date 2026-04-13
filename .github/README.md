# GitHub Configuration

Эта директория содержит конфигурационные файлы для GitHub репозитория.

## 📁 Структура

```
.github/
├── ISSUE_TEMPLATE/          # Шаблоны для Issues
│   ├── bug_report.md       # Шабло для баг-репортов
│   └── feature_request.md  # Шаблоны для запросов функций
├── workflows/              # GitHub Actions workflows
│   ├── python-tests.yml   # Автоматическое тестирование
│   └── docker-publish.yml # Публикация Docker образов
└── PULL_REQUEST_TEMPLATE.md # Шаблоны для PR
```

## 📋 Шаблоны Issues

### Bug Report

Используйте шаблон для сообщения об ошибках. Это поможет команде:
- Быстро воспроизвести проблему
- Понять ожидаемое поведение
- Определить affected версии

### Feature Request

Используйте шаблон для предложения новых функций. Включите:
- Описание проблемы, которую решает функция
- Предложенное решение
- Дополнительный контекст

## 🤖 GitHub Actions

### Python Tests

**Триггеры:**
- Push в `main`, `master`, `develop`
- Pull Request к этим веткам

**Что делает:**
- ✅ Запускает тесты на Python 3.11 и 3.12
- ✅ Запускает flake8 linter
- ✅ Собирает Docker образ
- ✅ Тестирует Docker Compose

### Docker Publish

**Триггеры:**
- Публикация release
- Push в `main`, `master`
- Теги в формате `v*`

**Что делает:**
- 🔨 Собирает Docker образ
- 📤 Публикует на Docker Hub
- 🏷️ Добавляет теги версий

## 📝 Pull Request Template

Каждый PR должен включать:
- Описание изменений
- Тип изменений (bugfix, feature, docs, etc.)
- Чек-лист проверки
- Результаты тестирования

## 🔒 Security

**Важно:** Не сообщайте о проблемах безопасности в публичных Issues!

Используйте:
- GitHub Security Advisories
- Личное сообщение maintainer'ам

## 📚 Дополнительная информация

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Issue Templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests)
- [CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
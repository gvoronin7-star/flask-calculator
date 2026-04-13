# Вклад в проект Flask Calculator

Спасибо за ваш интерес к проекту! Вот некоторые рекомендации для контрибьюторов.

## Как внести вклад

### 1. Fork и Clone репозитория

```bash
git clone https://github.com/YOUR_USERNAME/flask-calculator.git
cd flask-calculator
```

### 2. Создайте ветку

```bash
git checkout -b feature/your-feature-name
```

### 3. Внесите изменения

Следуйте стилю кода проекта:
- Используйте type hints
- Пишите docstrings
- Добавляйте тесты для новой функциональности

### 4. Протестируйте

```bash
python test_app.py
```

Все тесты должны быть зелеными!

### 5. Закоммитьте изменения

```bash
git add .
git commit -m "feat: описание изменений"
```

### 6. Отправьте на GitHub

```bash
git push origin feature/your-feature-name
```

### 7. Создайте Pull Request

Перейдите в репозиторий и создайте PR.

## Правила оформления кода

### Имена переменных и функций

- Используйте `snake_case` для переменных и функций
- Используйте `PascalCase` для классов

### Docstrings

```python
def calculate(expression: str) -> dict:
    """
    Вычисляет математическое выражение.
    
    Args:
        expression: Строка с математическим выражением
        
    Returns:
        Словарь с результатом или ошибкой
    """
    pass
```

### Тесты

Все новые функции должны иметь тесты:

```python
def test_new_feature():
    """Тест новой функции."""
    result = new_feature()
    assert result == expected
```

## Типы коммитов

Используйте Conventional Commits:

- `feat:` — новая функция
- `fix:` — исправление бага
- `docs:` — документация
- `style:` — форматирование
- `refactor:` — рефакторинг
- `test:` — тесты
- `chore:` — инструменты, конфигурация

## Вопросы?

Откройте issue для обсуждения.

Спасибо за вклад! 🎉
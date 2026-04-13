#!/bin/bash
# Скрипт запуска Flask-калькулятора для Linux/macOS

echo "🚀 Запуск Flask-калькулятора..."

# Проверка виртуального окружения
if [ ! -d "venv" ]; then
    echo "Создание виртуального окружения..."
    python3 -m venv venv
fi

# Активация виртуального окружения
echo "Активация виртуального окружения..."
source venv/bin/activate

# Установка зависимостей
echo "Установка зависимостей..."
pip install -r requirements.txt

# Запуск приложения
echo "Запуск сервера на http://localhost:5000"
python app.py

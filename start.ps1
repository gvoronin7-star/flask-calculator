# Скрипт запуска Flask-калькулятора на Windows

Write-Host "🚀 Запуск Flask-калькулятора..." -ForegroundColor Green

# Проверка виртуального окружения
if (-not (Test-Path "venv")) {
    Write-Host "Создание виртуального окружения..." -ForegroundColor Yellow
    python -m venv venv
}

# Активация виртуального окружения
Write-Host "Активация виртуального окружения..." -ForegroundColor Yellow
.\venv\Scripts\Activate.ps1

# Установка зависимостей
Write-Host "Установка зависимостей..." -ForegroundColor Yellow
pip install -r requirements.txt

# Запуск приложения
Write-Host "Запуск сервера на http://localhost:5000" -ForegroundColor Cyan
python app.py

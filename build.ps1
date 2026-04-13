# Скрипт сборки Docker-образа Flask-калькулятора

Write-Host "🔨 Сборка Docker-образа flask-calculator..." -ForegroundColor Green

docker build -t flask-calculator .

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Образ успешно создан!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Для запуска выполните:" -ForegroundColor Cyan
    Write-Host "  docker run -p 5000:5000 flask-calculator" -ForegroundColor White
} else {
    Write-Host "❌ Ошибка при сборке образа" -ForegroundColor Red
    exit 1
}

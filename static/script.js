/**
 * JavaScript для веб-калькулятора
 */

class Calculator {
    constructor() {
        this.expression = '';
        this.displayElement = document.getElementById('display');
        this.expressionElement = document.getElementById('expression');
        this.statusElement = document.getElementById('status');
        this.loaderElement = document.getElementById('loader');
        
        this.init();
    }
    
    init() {
        // Навешиваем обработчики событий на кнопки
        document.querySelectorAll('.btn').forEach(button => {
            button.addEventListener('click', (e) => this.handleButtonClick(e));
        });
        
        // Добавляем поддержку клавиатуры
        document.addEventListener('keydown', (e) => this.handleKeyboard(e));
        
        // Обновляем дисплей
        this.updateDisplay();
    }
    
    handleButtonClick(e) {
        const button = e.target;
        const value = button.dataset.value;
        const action = button.dataset.action;
        
        this.processInput(value, action);
    }
    
    handleKeyboard(e) {
        const key = e.key;
        
        // Цифры и операторы
        if (/[\d\+\-\*\/\.\(\)%]/.test(key)) {
            e.preventDefault();
            this.processInput(key, 'append');
        }
        // Enter или = для вычисления
        else if (key === 'Enter' || key === '=') {
            e.preventDefault();
            this.calculate();
        }
        // Backspace для удаления
        else if (key === 'Backspace') {
            e.preventDefault();
            this.backspace();
        }
        // Escape для очистки
        else if (key === 'Escape') {
            e.preventDefault();
            this.clear();
        }
    }
    
    processInput(value, action) {
        switch (action) {
            case 'clear':
                this.clear();
                break;
            case 'backspace':
                this.backspace();
                break;
            case 'append':
                this.append(value);
                break;
            case 'calculate':
                this.calculate();
                break;
            case 'function':
                this.appendFunction(value);
                break;
            case 'square':
                this.square();
                break;
        }
    }
    
    append(value) {
        // Заменяем отображаемые символы на программные
        let displayValue = value;
        if (value === '/') displayValue = '÷';
        if (value === '*') displayValue = '×';
        if (value === '-') displayValue = '−';
        
        // Добавляем пробелы вокруг операторов
        if (['+', '-', '*', '/'].includes(value)) {
            if (this.expression && !this.expression.endsWith(' ')) {
                this.expression += ' ';
            }
            this.expression += value + ' ';
        } else {
            this.expression += value;
        }
        
        this.updateDisplay();
        this.setStatus('', 'info');
    }
    
    appendFunction(func) {
        if (func === 'sqrt') {
            this.expression += 'sqrt(';
        }
        this.updateDisplay();
    }
    
    square() {
        if (this.expression) {
            this.expression += '^2';
            this.updateDisplay();
        }
    }
    
    backspace() {
        if (this.expression) {
            // Удаляем последний символ или группу
            this.expression = this.expression.slice(0, -1);
            this.updateDisplay();
        }
    }
    
    clear() {
        this.expression = '';
        this.updateDisplay();
        this.setStatus('', 'info');
    }
    
    async calculate() {
        if (!this.expression.trim()) {
            this.setStatus('Введите выражение', 'info');
            return;
        }
        
        // Показываем лоадер
        this.loaderElement.classList.add('active');
        this.setStatus('Вычисление...', 'info');
        
        try {
            const response = await fetch('/api/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    expression: this.expression
                })
            });
            
            const data = await response.json();
            
            if (data.success) {
                // Успешное вычисление
                this.expression = data.result;
                this.displayElement.style.fontSize = '42px';
                this.setStatus('Готово', 'success');
            } else {
                // Ошибка вычисления
                this.setStatus(data.error, 'error');
            }
            
        } catch (error) {
            console.error('Ошибка:', error);
            this.setStatus('Ошибка соединения с сервером', 'error');
        } finally {
            // Скрываем лоадер
            this.loaderElement.classList.remove('active');
            this.updateDisplay();
        }
    }
    
    updateDisplay() {
        // Отображаем выражение
        let displayExpression = this.expression
            .replace(/\*/g, '×')
            .replace(/\//g, '÷')
            .replace(/-/g, '−');
        
        this.expressionElement.textContent = displayExpression;
        
        // Отображаем текущее значение
        if (this.expression) {
            this.displayElement.textContent = this.expression
                .replace(/\*/g, '×')
                .replace(/\//g, '÷')
                .replace(/-/g, '−');
        } else {
            this.displayElement.textContent = '0';
        }
    }
    
    setStatus(message, type) {
        this.statusElement.textContent = message;
        this.statusElement.className = 'status ' + type;
        
        // Автоматическое скрытие через 3 секунды
        if (message) {
            setTimeout(() => {
                if (this.statusElement.textContent === message) {
                    this.setStatus('', '');
                }
            }, 3000);
        }
    }
}

// Инициализация калькулятора при загрузке страницы
document.addEventListener('DOMContentLoaded', () => {
    window.calculator = new Calculator();
});

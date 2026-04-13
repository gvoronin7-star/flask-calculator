/**
 * Monitor Dashboard JavaScript
 */

class MonitorDashboard {
    constructor() {
        this.autoRefreshInterval = null;
        this.init();
    }

    init() {
        this.bindEvents();
        this.startAutoRefresh();
        this.updateDashboard();
    }

    bindEvents() {
        document.getElementById('refresh-btn').addEventListener('click', () => {
            this.updateDashboard();
        });

        document.getElementById('calculate-btn').addEventListener('click', () => {
            this.calculateExpression();
        });

        document.getElementById('expression-input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.calculateExpression();
            }
        });
    }

    async updateDashboard() {
        await Promise.all([
            this.updateStats(),
            this.updateHistory(),
            this.updateServiceStatus()
        ]);
    }

    async updateServiceStatus() {
        try {
            const [backendResponse, redisResponse] = await Promise.all([
                fetch('/api/backend-health'),
                fetch('/api/redis-status')
            ]);

            const backend = await backendResponse.json();
            const redis = await redisResponse.json();

            // Backend status
            const backendBadge = document.getElementById('backend-status');
            if (backend.success) {
                backendBadge.textContent = '✓ Backend OK';
                backendBadge.className = 'status-badge success';
            } else {
                backendBadge.textContent = '✗ Backend Error';
                backendBadge.className = 'status-badge error';
            }

            // Redis status
            const redisBadge = document.getElementById('redis-status');
            if (redis.success) {
                redisBadge.textContent = '✓ Redis OK';
                redisBadge.className = 'status-badge success';
                
                // Redis uptime
                const uptime = redis.uptime_seconds || 0;
                const uptimeText = this.formatUptime(uptime);
                document.getElementById('redis-uptime').textContent = uptimeText;
            } else {
                redisBadge.textContent = '✗ Redis Error';
                redisBadge.className = 'status-badge error';
            }

        } catch (error) {
            console.error('Error updating service status:', error);
        }
    }

    async updateStats() {
        try {
            const response = await fetch('/api/stats');
            const data = await response.json();

            if (data.success) {
                document.getElementById('total-calculations').textContent = 
                    data.stats.total_calculations.toLocaleString();
                document.getElementById('total-errors').textContent = 
                    data.stats.total_errors.toLocaleString();
                document.getElementById('success-rate').textContent = 
                    data.success_rate + '%';

                this.renderOperationsChart(data.operations);
            }
        } catch (error) {
            console.error('Error updating stats:', error);
        }
    }

    async updateHistory() {
        try {
            const response = await fetch('/api/history');
            const data = await response.json();

            if (data.success) {
                this.renderHistory(data.history);
            }
        } catch (error) {
            console.error('Error updating history:', error);
        }
    }

    renderOperationsChart(operations) {
        const container = document.getElementById('operations-chart');
        container.innerHTML = '';

        const operationLabels = {
            addition: 'Сложение',
            subtraction: 'Вычитание',
            multiplication: 'Умножение',
            division: 'Деление',
            power: 'Степень',
            sqrt: 'Корень',
            percentage: 'Процент'
        };

        const maxCount = Math.max(...Object.values(operations), 1);

        Object.entries(operations).forEach(([op, count]) => {
            const bar = document.createElement('div');
            bar.className = 'operation-bar';
            
            const width = (count / maxCount) * 100;
            
            bar.innerHTML = `
                <div class="label" style="width: ${width}%; min-width: 60px;">
                    ${operationLabels[op] || op}
                </div>
                <div class="count">${count}</div>
            `;
            
            container.appendChild(bar);
        });
    }

    renderHistory(history) {
        const container = document.getElementById('history-list');
        container.innerHTML = '';

        if (history.length === 0) {
            container.innerHTML = '<div class="history-item">Нет записей в истории</div>';
            return;
        }

        history.forEach(record => {
            const item = document.createElement('div');
            item.className = `history-item ${record.success ? 'success' : 'error'}`;
            
            const timestamp = new Date(record.timestamp).toLocaleString('ru-RU');
            const result = record.success ? record.result : record.error;
            const resultClass = record.success ? 'success' : 'error';

            item.innerHTML = `
                <div>
                    <div class="history-expression">${this.escapeHtml(record.expression)}</div>
                    <div class="history-timestamp">${timestamp}</div>
                </div>
                <div class="history-result ${resultClass}">
                    ${record.success ? '=' : '✗'} ${this.escapeHtml(result)}
                </div>
            `;

            container.appendChild(item);
        });
    }

    async calculateExpression() {
        const input = document.getElementById('expression-input');
        const resultDisplay = document.getElementById('calculation-result');
        const expression = input.value.trim();

        if (!expression) {
            resultDisplay.textContent = 'Введите выражение!';
            resultDisplay.className = 'result-display error';
            return;
        }

        resultDisplay.textContent = 'Вычисляю...';
        resultDisplay.className = 'result-display loading';

        try {
            const response = await fetch('/api/calculate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ expression })
            });

            const data = await response.json();

            if (data.success) {
                resultDisplay.textContent = `= ${data.result}`;
                resultDisplay.className = 'result-display success';
            } else {
                resultDisplay.textContent = `✗ ${data.error}`;
                resultDisplay.className = 'result-display error';
            }

            // Обновляем дашборд после вычисления
            setTimeout(() => this.updateDashboard(), 500);

        } catch (error) {
            resultDisplay.textContent = 'Ошибка соединения';
            resultDisplay.className = 'result-display error';
        }
    }

    startAutoRefresh() {
        this.autoRefreshInterval = setInterval(() => {
            this.updateDashboard();
        }, 5000); // Обновление каждые 5 секунд
    }

    stopAutoRefresh() {
        if (this.autoRefreshInterval) {
            clearInterval(this.autoRefreshInterval);
        }
    }

    formatUptime(seconds) {
        if (!seconds || seconds === 0) return 'Just now';
        
        const days = Math.floor(seconds / 86400);
        const hours = Math.floor((seconds % 86400) / 3600);
        const mins = Math.floor((seconds % 3600) / 60);

        if (days > 0) return `${days}д ${hours}ч`;
        if (hours > 0) return `${hours}ч ${mins}м`;
        if (mins > 0) return `${mins}мин`;
        return 'Менее минуты';
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
}

// Инициализация при загрузке
document.addEventListener('DOMContentLoaded', () => {
    window.dashboard = new MonitorDashboard();
});
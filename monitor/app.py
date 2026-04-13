"""
Monitor Frontend - Веб-интерфейс для мониторинга калькулятора
"""
from flask import Flask, render_template, jsonify, request
import requests
import redis
import json
import os
from datetime import datetime

app = Flask(__name__)

# Конфигурация
BACKEND_URL = os.getenv('BACKEND_URL', 'http://localhost:5000')
REDIS_HOST = os.getenv('REDIS_HOST', 'localhost')
REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))


def get_redis_client():
    """Получить клиент Redis"""
    try:
        client = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            decode_responses=True
        )
        client.ping()
        return client
    except:
        return None


@app.route('/')
def index():
    """Главная страница мониторинга"""
    return render_template('index.html', backend_url=BACKEND_URL)


@app.route('/api/backend-health')
def backend_health():
    """Проверка здоровья бэкенда"""
    try:
        response = requests.get(f'{BACKEND_URL}/api/health', timeout=5)
        return jsonify({
            'success': True,
            'backend_status': response.json()
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })


@app.route('/api/history')
def get_history():
    """Получение истории вычислений"""
    client = get_redis_client()
    if not client:
        return jsonify({
            'success': False,
            'error': 'Redis не доступен'
        }), 503
    
    try:
        history = client.lrange('calculation_history', 0, 49)
        history_list = [json.loads(record) for record in history]
        
        return jsonify({
            'success': True,
            'history': history_list
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })


@app.route('/api/stats')
def get_stats():
    """Получение статистики"""
    client = get_redis_client()
    if not client:
        return jsonify({
            'success': False,
            'error': 'Redis не доступен'
        }), 503
    
    try:
        stats = {
            'total_calculations': int(client.get('stats:total_calculations') or 0),
            'total_errors': int(client.get('stats:total_errors') or 0),
        }
        
        # Получаем счётчики операций
        operations = {}
        for op in ['addition', 'subtraction', 'multiplication', 'division', 'power', 'sqrt', 'percentage']:
            count = int(client.get(f'sstats:operations:{op}') or 0)
            if count > 0:
                operations[op] = count
        
        # Вычисляем успешность
        total = stats['total_calculations'] + stats['total_errors']
        success_rate = 0
        if total > 0:
            success_rate = round((stats['total_calculations'] / total) * 100, 2)
        
        return jsonify({
            'success': True,
            'stats': stats,
            'operations': operations,
            'success_rate': success_rate
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })


@app.route('/api/redis-status')
def redis_status():
    """Статус Redis"""
    client = get_redis_client()
    if not client:
        return jsonify({
            'success': False,
            'connected': False
        })
    
    try:
        info = client.info('server')
        return jsonify({
            'success': True,
            'connected': True,
            'redis_version': info.get('redis_version', 'unknown'),
            'uptime_seconds': int(info.get('uptime_in_seconds', 0))
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })


@app.route('/api/calculate', methods=['POST'])
def calculate_proxy():
    """Прокси запрос к бэкенду"""
    try:
        data = request.get_json()
        response = requests.post(
            f'{BACKEND_URL}/api/calculate',
            json=data,
            timeout=10
        )
        return jsonify(response.json()), response.status_code
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    app.run(
        debug=True,
        host='0.0.0.0',
        port=8080
    )
"""
Flask веб-приложение калькулятора.
"""
from flask import Flask, render_template, request, jsonify
from common import safe_eval, format_result, save_to_history
import logging

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)


@app.route('/')
def index():
    """Главная страница с калькулятором."""
    return render_template('index.html')


@app.route('/api/calculate', methods=['POST'])
def calculate():
    """
    API для вычисления математического выражения.
    
    Expected JSON body:
        {
            "expression": "2 + 2 * 2"
        }
    
    Returns:
        JSON:
            {
                "success": true,
                "result": "6",
                "expression": "2 + 2 * 2"
            }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'Нет данных в запросе'
            }), 400
        
        expression = data.get('expression', '')
        
        if not expression:
            return jsonify({
                'success': False,
                'error': 'Пустое выражение'
            }), 400
        
        logger.info(f"Вычисление выражения: {expression}")
        
        # Вычисляем результат
        result = safe_eval(expression)
        formatted_result = format_result(result)
        
        # Сохраняем в историю
        save_to_history(expression, formatted_result, success=True)
        
        logger.info(f"Результат: {formatted_result}")
        
        return jsonify({
            'success': True,
            'result': formatted_result,
            'expression': expression
        })
        
    except ZeroDivisionError as e:
        logger.error(f"Деление на ноль: {expression}")
        save_to_history(expression, None, success=False, error='Деление на ноль')
        return jsonify({
            'success': False,
            'error': 'Деление на ноль'
        }), 400
        
    except (ValueError, NameError, SyntaxError) as e:
        logger.error(f"Ошибка вычисления: {expression} - {e}")
        save_to_history(expression, None, success=False, error=str(e))
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400
        
    except Exception as e:
        logger.exception(f"Неожиданная ошибка: {e}")
        save_to_history(expression, None, success=False, error='Внутренняя ошибка сервера')
        return jsonify({
            'success': False,
            'error': 'Внутренняя ошибка сервера'
        }), 500


@app.route('/api/health')
def health_check():
    """API для проверки работоспособности сервиса."""
    return jsonify({
        'status': 'ok',
        'service': 'calculator'
    })


@app.route('/api/history')
def get_history():
    """API для получения истории вычислений."""
    from common import get_redis_client
    import json
    
    client = get_redis_client()
    if not client:
        return jsonify({
            'success': False,
            'error': 'Redis не доступен'
        }), 503
    
    try:
        # Получаем последние 20 записей
        history = client.lrange('calculation_history', 0, 19)
        history_list = [json.loads(record) for record in history]
        
        # Получаем статистику
        stats = {
            'total_calculations': int(client.get('stats:total_calculations') or 0),
            'total_errors': int(client.get('stats:total_errors') or 0),
        }
        
        return jsonify({
            'success': True,
            'history': history_list,
            'stats': stats
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/stats')
def get_stats():
    """API для получения статистики."""
    from common import get_redis_client
    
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
        
        return jsonify({
            'success': True,
            'stats': stats,
            'operations': operations
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Обработчик ошибки 404."""
    return jsonify({
        'success': False,
        'error': 'Ресурс не найден'
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Обработчик ошибки 500."""
    return jsonify({
        'success': False,
        'error': 'Внутренняя ошибка сервера'
    }), 500


if __name__ == '__main__':
    # Запуск в режиме разработки
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000
    )

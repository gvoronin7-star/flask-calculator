"""
Общая логика вычислений для калькулятора.
Используется как Tkinter, так и Flask версиями.
"""
import math
import re
import redis
import json
import os
from datetime import datetime


# Инициализация Redis клиента
def get_redis_client():
    """Получить клиент Redis"""
    redis_host = os.getenv('REDIS_HOST', 'localhost')
    redis_port = int(os.getenv('REDIS_PORT', 6379))
    redis_db = int(os.getenv('REDIS_DB', 0))
    
    try:
        client = redis.Redis(
            host=redis_host,
            port=redis_port,
            db=redis_db,
            decode_responses=True
        )
        # Проверка подключения
        client.ping()
        return client
    except redis.ConnectionError:
        return None


def save_to_history(expression, result, success=True, error=None):
    """Сохранить вычисление в историю Redis"""
    client = get_redis_client()
    if not client:
        return
    
    try:
        record = {
            'expression': expression,
            'result': result,
            'success': success,
            'error': error,
            'timestamp': datetime.utcnow().isoformat()
        }
        
        # Добавляем в список истории (последние 100 записей)
        client.lpush('calculation_history', json.dumps(record))
        client.ltrim('calculation_history', 0, 99)  # Храним только последние 100
        
        # Обновляем статистику
        if success:
            client.incr('stats:total_calculations')
            # Счётчик для конкретной операции
            op_type = _detect_operation_type(expression)
            client.incr(f'sstats:operations:{op_type}')
        else:
            client.incr('stats:total_errors')
        
    except Exception as e:
        print(f"Ошибка сохранения в Redis: {e}")


def _detect_operation_type(expression):
    """Определить тип операции из выражения"""
    expr = expression.lower()
    if 'sqrt' in expr:
        return 'sqrt'
    elif '^' in expr or '**' in expr:
        return 'power'
    elif '%' in expr and '/' not in expr:
        return 'percentage'
    elif '+' in expr:
        return 'addition'
    elif '-' in expr:
        return 'subtraction'
    elif '*' in expr:
        return 'multiplication'
    elif '/' in expr:
        return 'division'
    else:
        return 'other'


def safe_eval(expression):
    """
    Безопасное вычисление математического выражения.
    
    Args:
        expression (str): Математическое выражение
        
    Returns:
        float/int: Результат вычисления
        
    Raises:
        ValueError: Если выражение содержит недопустимые символы
        ZeroDivisionError: При делении на ноль
        Exception: При других ошибках вычисления
    """
    if not expression or not expression.strip():
        raise ValueError("Пустое выражение")
    
    # Разрешаем только цифры, операторы, скобки и математические функции
    allowed_pattern = r'^[\d\s\+\-\*\/\(\)\.\%\^\*sqrt]+$'
    if not re.match(allowed_pattern, expression):
        raise ValueError("Недопустимые символы в выражении")
    
    # Замена символов на Python-совместимые
    expr = expression.strip()
    expr = expr.replace('√', 'sqrt')
    expr = expr.replace('^', '**')
    expr = expr.replace('×', '*')
    expr = expr.replace('÷', '/')
    expr = expr.replace('−', '-')
    
    # Обработка процентов с учётом контекста
    # В обычных калькуляторах % работает так:
    # - "15%" → 0.15 (унарный оператор)
    # - "200 + 15%" → 200 + (15% от 200) = 230
    # - "100 * 10%" → 100 * (10/100) = 10
    # - "200 - 10%" → 200 - (10% от 200) = 180
    
    import re as regex_module
    
    def process_percentage(expr_str):
        """
        Обработка процентов с учётом контекста операции.
        Ищем паттерн: число оператор число%
        и преобразуем в: число оператор (число/100 * число_перед_оператором)
        """
        result = expr_str
        
        # Паттерн: (число или закрывающая скобка) оператор %
        # +, -, *, / перед %
        # Заменяем: A + B% → A + (B/100 * A)
        # Заменяем: A * B% → A * (B/100)  (для умножения просто делим на 100)
        # Заменяем: A / B% → A / (B/100)  (для деления просто делим на 100)
        
        # Паттерн для операций + и -
        # Ищем: число оператор число%
        pattern_add_sub = r'(\d+\.?\d*)\s*([\+\-])\s*(\d+\.?\d*)\s*%'
        
        def repl_add_sub(match):
            left = float(match.group(1))
            operator = match.group(2)
            right = float(match.group(3))
            
            # Для + и -: процент от левого числа
            percent_value = (right / 100) * left
            
            if operator == '+':
                return f"{left} + {percent_value}"
            else:
                return f"{left} - {percent_value}"
        
        result = regex_module.sub(pattern_add_sub, repl_add_sub, result)
        
        # Паттерн для операций * и /
        # Для них процент работает как простое деление на 100
        pattern_mul_div = r'(\d+\.?\d*)\s*([\*\/])\s*(\d+\.?\d*)\s*%'
        
        def repl_mul_div(match):
            left = match.group(1)
            operator = match.group(2)
            right = match.group(3)
            
            # Для * и /: просто делим правое число на 100
            return f"{left} {operator} ({right}/100)"
        
        result = regex_module.sub(pattern_mul_div, repl_mul_div, result)
        
        # Если остался изолированный % (унарный случай)
        result = regex_module.sub(r'(\d+\.?\d*)\s*%', r'\1/100', result)
        
        return result
    
    expr = process_percentage(expr)
    
    # Определяем разрешённые имена и функции
    allowed_names = {
        'sqrt': math.sqrt,
        'pow': pow,
        'abs': abs,
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'log': math.log,
        'log10': math.log10,
        'exp': math.exp,
        'pi': math.pi,
        'e': math.e
    }
    
    # Компилируем выражение
    try:
        code = compile(expr, '<string>', 'eval')
    except SyntaxError as e:
        raise ValueError(f"Ошибка синтаксиса: {e}")
    
    # Проверяем, что используются только разрешённые имена
    for name in code.co_names:
        if name not in allowed_names:
            raise NameError(f"Недопустимое имя: {name}")
    
    # Вычисляем результат
    try:
        result = eval(code, {"__builtins__": {}}, allowed_names)
    except ZeroDivisionError:
        raise ZeroDivisionError("Деление на ноль")
    except OverflowError:
        raise ValueError("Число слишком большое")
    except Exception as e:
        raise ValueError(f"Ошибка вычисления: {e}")
    
    # Проверка на бесконечность и NaN
    if isinstance(result, float):
        if math.isinf(result) or math.isnan(result):
            raise ValueError("Недопустимый результат")
        # Округление до 10 знаков для избежания проблем с плавающей точкой
        result = round(result, 10)
    
    return result


def format_result(value):
    """
    Форматирование результата для отображения.
    
    Args:
        value: Числовое значение
        
    Returns:
        str: Отформатированная строка
    """
    if isinstance(value, float):
        # Убираем лишние нули после запятой
        formatted = f"{value:.10f}".rstrip('0').rstrip('.')
        return formatted
    return str(value)

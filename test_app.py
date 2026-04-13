"""
Тесты для Flask-калькулятора
"""
import unittest
import json
import sys
import os

# Добавляем родительскую директорию в путь для импорта
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app
from common import safe_eval, format_result


class TestCalculatorLogic(unittest.TestCase):
    """Тесты для логики вычислений"""
    
    def test_addition(self):
        """Тест сложения"""
        result = safe_eval("2 + 2")
        self.assertEqual(result, 4)
    
    def test_subtraction(self):
        """Тест вычитания"""
        result = safe_eval("10 - 3")
        self.assertEqual(result, 7)
    
    def test_multiplication(self):
        """Тест умножения"""
        result = safe_eval("6 * 7")
        self.assertEqual(result, 42)
    
    def test_division(self):
        """Тест деления"""
        result = safe_eval("10 / 2")
        self.assertEqual(result, 5)
    
    def test_division_by_zero(self):
        """Тест деления на ноль"""
        with self.assertRaises(ZeroDivisionError):
            safe_eval("10 / 0")
    
    def test_decimal_numbers(self):
        """Тест дробных чисел"""
        result = safe_eval("2.5 + 3.5")
        self.assertEqual(result, 6.0)
    
    def test_square_root(self):
        """Тест квадратного корня"""
        result = safe_eval("sqrt(16)")
        self.assertEqual(result, 4)
    
    def test_power(self):
        """Тест возведения в степень"""
        result = safe_eval("2 ^ 3")
        self.assertEqual(result, 8)
    
    def test_square(self):
        """Тест возведения в квадрат"""
        result = safe_eval("5 ^ 2")
        self.assertEqual(result, 25)
    
    def test_percentage(self):
        """Тест процента (унарный)"""
        result = safe_eval("100 %")
        self.assertEqual(result, 1)
    
    def test_percentage_addition(self):
        """Тест процента при сложении: 200 + 15% = 230"""
        result = safe_eval("200 + 15 %")
        self.assertEqual(result, 230)
    
    def test_percentage_subtraction(self):
        """Тест процента при вычитании: 200 - 10% = 180"""
        result = safe_eval("200 - 10 %")
        self.assertEqual(result, 180)
    
    def test_percentage_multiplication(self):
        """Тест процента при умножении: 100 * 10% = 10"""
        result = safe_eval("100 * 10 %")
        self.assertEqual(result, 10)
    
    def test_percentage_division(self):
        """Тест процента при делении: 100 / 50% = 200"""
        result = safe_eval("100 / 50 %")
        self.assertEqual(result, 200)
    
    def test_percentage_with_parentheses(self):
        """Тест процента со скобками: (100 + 50) * 10% = 15"""
        result = safe_eval("(100 + 50) * 10 %")
        self.assertEqual(result, 15)
    
    def test_parentheses(self):
        """Тест скобок"""
        result = safe_eval("(2 + 3) * 4")
        self.assertEqual(result, 20)
    
    def test_complex_expression(self):
        """Тест сложного выражения"""
        result = safe_eval("(10 + 5) / 3 + 2")
        self.assertEqual(result, 7)
    
    def test_negative_number(self):
        """Тест отрицательного числа"""
        result = safe_eval("-5 + 3")
        self.assertEqual(result, -2)
    
    def test_invalid_expression(self):
        """Тест некорректного выражения"""
        with self.assertRaises(ValueError):
            safe_eval("abc + 123")
    
    def test_empty_expression(self):
        """Тест пустого выражения"""
        with self.assertRaises(ValueError):
            safe_eval("")
    
    def test_format_result_float(self):
        """Тест форматирования float"""
        result = format_result(3.1415926535)
        self.assertEqual(result, "3.1415926535")
    
    def test_format_result_integer(self):
        """Тест форматирования int"""
        result = format_result(42)
        self.assertEqual(result, "42")
    
    def test_format_result_trailing_zeros(self):
        """Тест удаления нулей после запятой"""
        result = format_result(3.5000000000)
        self.assertEqual(result, "3.5")


class TestFlaskAPI(unittest.TestCase):
    """Тесты для Flask API"""
    
    def setUp(self):
        """Настройка тестового клиента"""
        app.config['TESTING'] = True
        self.client = app.test_client()
    
    def test_home_page(self):
        """Тест главной страницы"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_health_check(self):
        """Тест проверки работоспособности"""
        response = self.client.get('/api/health')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['status'], 'ok')
    
    def test_calculate_addition(self):
        """Тест вычисления сложения через API"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': '2 + 2'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['result'], '4')
    
    def test_calculate_division(self):
        """Тест вычисления деления через API"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': '10 / 2'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['result'], '5')
    
    def test_calculate_division_by_zero(self):
        """Тест деления на ноль через API"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': '10 / 0'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertFalse(data['success'])
        self.assertIn('делен', data['error'].lower())
    
    def test_calculate_square_root(self):
        """Тест квадратного корня через API"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': 'sqrt(16)'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['result'], '4')
    
    def test_calculate_power(self):
        """Тест возведения в степень через API"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': '2 ^ 3'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['result'], '8')
    
    def test_calculate_parentheses(self):
        """Тест скобок через API"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': '(2 + 3) * 4'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['result'], '20')
    
    def test_calculate_percentage(self):
        """Тест процента через API: 100% = 1"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': '100 %'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['result'], '1')
    
    def test_calculate_percentage_addition(self):
        """Тест процента при сложении через API: 200 + 15% = 230"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': '200 + 15 %'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['result'], '230')
    
    def test_calculate_percentage_subtraction(self):
        """Тест процента при вычитании через API: 200 - 10% = 180"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': '200 - 10 %'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        self.assertEqual(data['result'], '180')
    
    def test_calculate_empty_expression(self):
        """Тест пустого выражения через API"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': ''}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertFalse(data['success'])
    
    def test_calculate_invalid_expression(self):
        """Тест некорректного выражения через API"""
        response = self.client.post('/api/calculate',
            data=json.dumps({'expression': 'abc + xyz'}),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertFalse(data['success'])
    
    def test_404_error(self):
        """Тест ошибки 404"""
        response = self.client.get('/nonexistent')
        self.assertEqual(response.status_code, 404)


def run_tests():
    """Запуск всех тестов"""
    print("=" * 60)
    print("Запуск тестов Flask-калькулятора")
    print("=" * 60)
    
    # Создаем тестовый запускщик
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Добавляем тесты
    suite.addTests(loader.loadTestsFromTestCase(TestCalculatorLogic))
    suite.addTests(loader.loadTestsFromTestCase(TestFlaskAPI))
    
    # Запускаем тесты
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("=" * 60)
    print(f"Результат: {result.testsRun - len(result.failures) - len(result.errors)} из {result.testsRun} тестов пройдено")
    print("=" * 60)
    
    if result.failures:
        print("\n❌ Неудачи:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback}")
    
    if result.errors:
        print("\n❌ Ошибки:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback}")
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)

import unittest
from .. main import check_month, check_email, discriminant, solution, create_folder_on_yandex_disk

class TestMain(unittest.TestCase):

    def test_check_month(self):
    # Решение задачи №1 unit - tests
    # Тест решения задания "Сезон года" из урока
    # "Условные конструкции. Операции сравнения"

        params = (
            (1, 'Зима'),
            (2, 'Зима'),
            (12, 'Зима'),
            (3, 'Весна'),
            (4, 'Весна'),
            (5, 'Весна'),
            (6, 'Лето'),
            (7, 'Лето'),
            (8, 'Лето'),
            (9, 'Осень'),
            (10, 'Осень'),
            (11, 'Осень')
        )
        for i, (x, expected) in enumerate(params):
            with self.subTest(i):
                result = check_month(x)
                self.assertEqual(expected, result)

    def test_check_email(self):
    # Решение задачи №1 unit - tests
    # Тест решения задания "Проверка email" из урока
    # "Введение в типы данных"

        params = (
                     ('Helloworld@.ru', True),
                     ('мояпочта@нетология.ру', True),
                     ('python@email@net', False),
                     (' em@il.ru', False),
        )
        for i, (x, expected) in enumerate(params):
            with self.subTest(i):
                result = check_email(x)
                self.assertEqual(expected, result)

    def test_discriminant(self):
    # Решение задачи №1 unit - tests
    # Тест решения задания "Квадратное уравнение" из урока
    # "Функции - использование встроенных и создание собственных"

        params = (
            (1, 8, 15, '-3.0 -5.0'),
            (1, -13, 12, '12.0 1.0'),
            (-4, 28, -49, '3.5'),
            (1, 1, 1, 'корней нет')
        )
        for i, (x, y, z, expected) in enumerate(params):
            with self.subTest(i):
                result = solution(x, y, z)
                self.assertEqual(expected, result)

    def test_create_folder_on_yandex_disk(self):
    # Решение задачи №2 Автотест API Яндекса

        params = (
            ('netology', 201),
            ('netology', 409),
        )
        for i, (x, expected) in enumerate(params):
            with self.subTest(i):
                result = create_folder_on_yandex_disk(x)
                self.assertEqual(expected, result)

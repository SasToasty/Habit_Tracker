import unittest


from habit import bad_habits, create_habit, show_all_habit, edit_habit, delete_habit


class TestHabitFunctions(unittest.TestCase):
    """Тесты для funct.py"""

    def setUp(self):
        """Создание набора привычек для тестов"""
        bad_habits.clear() # Гарантируем, что список пуст перед стартом теста


    def test_create_habit(self):
        """Проверяет создание вредной привычки"""
        create_habit('алкоголь')

        self.assertIn('Алкоголь', bad_habits)

    def test_create_exists_habit(self):
        """Проверяет создание уже существующей привычки с разным регистрами и пробелами"""
        create_habit('алкоголь')
        status = create_habit(' АЛКОГОЛЬ ')

        self.assertEqual(status, 'already_exists')
        self.assertEqual(len(bad_habits), 1)

    def test_create_habit_empty_string(self):
        """Проверяет пустую строку при создании привычки"""
        status = create_habit('  ')

        self.assertEqual(status, 'empty')

    def test_delete_habit(self):
        """Проверяет удаление существующей привычки с разным регистрами и пробелами"""
        create_habit('алкоголь')
        delete_habit(' АЛКОГОЛЬ ')

        self.assertEqual(len(bad_habits), 0)

    def test_delete_habit_empty(self):
        """Проверяет удаление не существующей привычки с разным регистрами и пробелами"""
        status = delete_habit(' АЛКОГОЛЬ ')
        self.assertFalse(status)

    def test_show_all_habit(self):
        """Проверяет корректное отображение привычек"""
        create_habit(' АЛКОГОЛЬ ')
        create_habit(' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ')

        result = show_all_habit()
        self.assertEqual(result, 'Алкоголь, Игромания каждый день')

    def test_show_empty_habit_list(self):
        """Проверяет возврат пустой строки, если список привычек пуст"""
        result = show_all_habit()
        self.assertEqual(result, '')

    def test_edit_success_habit(self):
        """Проверяет возврат 'success' при попытке изменить привычку"""
        create_habit(' АЛКОГОЛЬ ')
        create_habit(' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ')

        test_cases = [
            (' АЛКОГОЛЬ ', ' АЛКОГОЛЬ НА ВЫХОДНЫХ '),
            (' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ', ' ИГРОМАНИЯ КАЖДЫЙ ВЕЧЕР '),
        ]

        for old_name, new_name in test_cases:
            with self.subTest(old_name=old_name, new_name=new_name):
                flag = edit_habit(old_name, new_name)
                self.assertEqual(flag, 'success')

    def test_edit_already_exists_habit(self):
        """Проверяет возврат 'already_exist' при попытке изменить на уже существующую привычку"""
        create_habit(' АЛКОГОЛЬ ')
        create_habit(' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ')

        test_cases = [
            (' АЛКОГОЛЬ ', ' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ '),
            (' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ', ' АЛКОГОЛЬ '),
        ]

        for old_name, new_name in test_cases:
            with self.subTest(old_name=old_name, new_name=new_name):
                flag = edit_habit(old_name, new_name)
                self.assertEqual(flag, 'already_exists')


    def test_edit_not_found_habit(self):
        """Проверяет возврат 'not_found' при попытке изменить несуществующую привычку"""
        create_habit(' АЛКОГОЛЬ ')
        create_habit(' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ')

        # Наборы тестовых данных: (кого_ищем, на_что_меняем)
        test_cases = [
            (' КОФЕ ', ' ЛУДОМАНИЯ '),
            (' КОФЕ ПО УТРАМ ', ' ЛУДОМАНИЯ КАЖДЫЙ ДЕНЬ '),
        ]

        for old_name, new_name in test_cases:
            with self.subTest(old_name=old_name, new_name=new_name):
                flag = edit_habit(old_name, new_name)
                self.assertEqual(flag, 'not_found')



if __name__ == '__main__':
    unittest.main()
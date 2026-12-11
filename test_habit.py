import unittest
import os

from habit import HabitManager


class TestHabitManager(unittest.TestCase):
    """Тесты для habit.py"""

    def setUp(self):
        """Создаёт чистый экземпляр трекера перед каждым тестом"""
        self.hm = HabitManager('test_habits.json')

    def tearDown(self):
        if os.path.exists('test_habits.json'):
            os.remove('test_habits.json')

    def test_has_habits(self):
        """Проверяет возврат 'False' на пустом списке и 'True' после добавления новой"""
        status = self.hm.has_habits()
        self.assertFalse(status)

        self.hm.create_habit('алкоголь')
        status = self.hm.has_habits()
        self.assertTrue(status)


    def test_create_habit(self):
        """Проверяет создание вредной привычки"""
        status = self.hm.create_habit('алкоголь')

        self.assertEqual(status, 'success')
        self.assertIn('Алкоголь', self.hm.bad_habits)

    def test_create_exists_habit(self):
        """Проверяет создание уже существующей привычки с разным регистрами и пробелами"""
        self.hm.create_habit('алкоголь')
        status = self.hm.create_habit(' АЛКОГОЛЬ ')

        self.assertEqual(status, 'already_exists')
        self.assertEqual(len(self.hm.bad_habits), 1)

    def test_create_habit_empty_string(self):
        """Проверяет пустую строку при создании привычки"""
        status = self.hm.create_habit('  ')

        self.assertEqual(status, 'empty')

    def test_delete_habit(self):
        """Проверяет удаление существующей привычки с разным регистрами и пробелами"""
        self.hm.create_habit('алкоголь')
        status = self.hm.delete_habit(' АЛКОГОЛЬ ')

        self.assertTrue(status)
        self.assertEqual(len(self.hm.bad_habits), 0)

    def test_delete_habit_empty(self):
        """Проверяет удаление не существующей привычки с разным регистрами и пробелами"""
        status = self.hm.delete_habit(' АЛКОГОЛЬ ')
        self.assertFalse(status)

    def test_show_all_habit(self):
        """Проверяет корректное отображение привычек"""
        self.hm.create_habit(' АЛКОГОЛЬ ')
        self.hm.create_habit(' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ')

        result = self.hm.show_all_habit()
        self.assertEqual(result, 'Алкоголь, Игромания каждый день')

    def test_show_empty_habit_list(self):
        """Проверяет возврат пустой строки, если список привычек пуст"""
        result = self.hm.show_all_habit()
        self.assertEqual(result, '')

    def test_edit_success_habit(self):
        """Проверяет возврат 'success' при попытке изменить привычку"""
        self.hm.create_habit(' АЛКОГОЛЬ ')
        self.hm.create_habit(' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ')

        test_cases = [
            (' АЛКОГОЛЬ ', ' АЛКОГОЛЬ НА ВЫХОДНЫХ '),
            (' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ', ' ИГРОМАНИЯ КАЖДЫЙ ВЕЧЕР '),
        ]

        for old_name, new_name in test_cases:
            with self.subTest(old_name=old_name, new_name=new_name):
                flag = self.hm.edit_habit(old_name, new_name)
                self.assertEqual(flag, 'success')

    def test_edit_already_exists_habit(self):
        """Проверяет возврат 'already_exist' при попытке изменить на уже существующую привычку"""
        self.hm.create_habit(' АЛКОГОЛЬ ')
        self.hm.create_habit(' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ')

        test_cases = [
            (' АЛКОГОЛЬ ', ' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ '),
            (' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ', ' АЛКОГОЛЬ '),
        ]

        for old_name, new_name in test_cases:
            with self.subTest(old_name=old_name, new_name=new_name):
                flag = self.hm.edit_habit(old_name, new_name)
                self.assertEqual(flag, 'already_exists')

    def test_edit_empty_habit(self):
        """Проверяет возврат 'empty' при попытке редактирования, когда список привычек пуст"""

        test_cases = [
            (' АЛКОГОЛЬ ', ' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ '),
            (' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ', ' АЛКОГОЛЬ '),
        ]

        for old_name, new_name in test_cases:
            with self.subTest(old_name=old_name, new_name=new_name):
                flag = self.hm.edit_habit(old_name, new_name)
                self.assertEqual(flag, 'empty')

    def test_edit_empty_name_habit(self):
        """Проверяет возврат 'empty_name' при попытке изменить привычку на пустое название"""
        self.hm.create_habit(' АЛКОГОЛЬ ')
        self.hm.create_habit(' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ')

        test_cases = [
            (' АЛКОГОЛЬ ', '  '),
            (' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ', '  '),
        ]

        for old_name, new_name in test_cases:
            with self.subTest(old_name=old_name, new_name=new_name):
                flag = self.hm.edit_habit(old_name, new_name)
                self.assertEqual(flag, 'empty_name')


    def test_edit_not_found_habit(self):
        """Проверяет возврат 'not_found' при попытке изменить несуществующую привычку"""
        self.hm.create_habit(' АЛКОГОЛЬ ')
        self.hm.create_habit(' ИГРОМАНИЯ КАЖДЫЙ ДЕНЬ ')

        # Наборы тестовых данных: (кого_ищем, на_что_меняем)
        test_cases = [
            (' КОФЕ ', ' ЛУДОМАНИЯ '),
            (' КОФЕ ПО УТРАМ ', ' ЛУДОМАНИЯ КАЖДЫЙ ДЕНЬ '),
        ]

        for old_name, new_name in test_cases:
            with self.subTest(old_name=old_name, new_name=new_name):
                flag = self.hm.edit_habit(old_name, new_name)
                self.assertEqual(flag, 'not_found')


    def test_save_and_load_from_json(self):
        """Проверяет, что сохранённые привычки подгружаются при новом запуске"""
        self.hm.create_habit(' АЛКОГОЛЬ ')
        new_hm = HabitManager('test_habits.json')
        self.assertEqual(new_hm.bad_habits,['Алкоголь'])




if __name__ == '__main__':
    unittest.main()
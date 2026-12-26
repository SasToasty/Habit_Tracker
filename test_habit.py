import unittest
from datetime import datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from habit import HabitManager


class TestHabitManager(unittest.TestCase):
    """Тесты для habit.py"""

    def setUp(self):
        """Создаёт чистый экземпляр трекера перед каждым тестом"""
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "test_habits.json"
        self.hm = HabitManager(self.path)

    def test_has_habits(self):
        """Проверяет возврат 'False' на пустом словаре и 'True' после добавления новой"""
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
        self.assertEqual(set(result), {'Алкоголь', 'Игромания каждый день'})
        for elapsed in result.values():
            self.assertIsInstance(elapsed, timedelta)

    def test_show_empty_habit_list(self):
        """Проверяет возврат пустого словаря, если словарь привычек пуст"""
        result = self.hm.show_all_habit()
        self.assertEqual(result, {})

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
        """Проверяет возврат 'empty' при попытке редактирования, когда словарь привычек пуст"""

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
        new_hm = HabitManager(self.path)
        self.assertIn("Алкоголь", new_hm.bad_habits)
        self.assertEqual(new_hm.bad_habits, self.hm.bad_habits)

    def test_default_path_after_move(self):
        """Файл рядом с модулем читается независимо от каталога запуска."""
        module = self.path.with_name("habit.py")
        with patch("habit.__file__", str(module)):
            HabitManager().create_habit("Пример")
            self.assertTrue(module.with_name("habits.json").is_file())
            self.assertIn("Пример", HabitManager().bad_habits)

    def test_recurrence_resets_saved_time(self):
        """После сброса отсчёт начинается заново и сохраняется в JSON."""
        with patch("habit.datetime", wraps=datetime) as clock:
            clock.now.return_value = datetime(2026, 1, 1, 12)
            self.hm.create_habit("Пример")
            clock.now.return_value += timedelta(days=2)
            self.assertEqual(self.hm.get_habit_time("Пример"), timedelta(days=2))
            self.assertTrue(self.hm.recurrence_habit(" пример "))
            self.assertEqual(HabitManager(self.path).get_habit_time("Пример"), timedelta(0))


if __name__ == "__main__":
    unittest.main()

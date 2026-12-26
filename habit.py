import json
from pathlib import Path
from datetime import datetime

class HabitManager:
    """CRUD Привычек"""
    def __init__(self, filename=None):
        if filename is None:
            self.filename = Path(__file__).resolve().with_name('habits.json')
        else:
            self.filename = Path(filename)
        self.bad_habits = self._load_habits()


    @staticmethod
    def _format_name(name):
        """Внутренний метод для очистки пробелов и приведения к единому регистру"""
        return name.strip().capitalize()


    def has_habits(self):
        """Возвращает True, если в списке есть хотя бы одна привычка"""
        return bool(self.bad_habits)


    def _save_habits(self):
        """Сохраняет привычки в 'habits.json'"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.bad_habits, f, ensure_ascii=False, indent=2)


    def _load_habits(self):
        """Читает привычки из 'habits.json'"""
        try:
            with open(self.filename, 'r',  encoding='utf-8') as f:
                data = json.load(f)
            if not isinstance(data, dict):
                raise ValueError(f"В файле {self.filename} ожидается словарь привычек.")
            return data
        except FileNotFoundError:
            return {}


    def _get_current_time(self, name):
        """Сбрасывает время привычки"""
        self.bad_habits[name] = datetime.now().replace(microsecond=0).isoformat()


    def create_habit(self, name):
        """Создание новой привычки"""
        habit = self._format_name(name)  #Вызываем наш метод-помощник
        if habit == '':
            return 'empty'
        elif habit in self.bad_habits:
            return 'already_exists'
        else:
            self._get_current_time(habit)
            self._save_habits()
        return 'success'


    def show_all_habit(self):
        """Отображает все существующие привычки"""
        result = {}
        if self.bad_habits:
            for habit in self.bad_habits:
                result[habit] = self.get_habit_time(habit)
            return result
        return {}


    def delete_habit(self, name):
        """Удаляет созданную привычку"""
        habit = self._format_name(name)
        if habit in self.bad_habits:
            del self.bad_habits[habit]
            self._save_habits()
            return True
        return False


    def edit_habit(self, name, new_name):
        """Изменяет название старой привычки на новую"""
        habit = self._format_name(name)
        new_habit = self._format_name(new_name)

        if len(self.bad_habits) > 0:
            if new_habit == '':
                return 'empty_name'
            elif new_habit in self.bad_habits:
                return 'already_exists'
            elif habit in self.bad_habits:
                self.bad_habits[new_habit] = self.bad_habits.pop(habit)
                self._save_habits()
                return 'success'
            else:
                return 'not_found'
        return 'empty'

    def recurrence_habit(self, name):
        """Сбрасывает время у привычки (рецидив)"""
        habit = self._format_name(name)
        if habit in self.bad_habits:
            self._get_current_time(habit)
            self._save_habits()
            return True
        return False


    def get_habit_time(self, name):
        habit = self._format_name(name)
        start_time = datetime.fromisoformat(self.bad_habits[habit])
        delta_time = datetime.now().replace(microsecond=0) - start_time
        return delta_time



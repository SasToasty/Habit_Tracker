class HabitManager:
    """CRUD Привычек"""
    def __init__(self):
        self.bad_habits = []


    @staticmethod
    def _format_name(name):
        """Внутренний метод для очистки пробелов и приведения к единому регистру"""
        return name.strip().capitalize()


    def has_habits(self):
        """Возвращает True, если в списке есть хотя бы одна привычка"""
        return bool(self.bad_habits)


    def create_habit(self, name):
        """Создание новой привычки"""
        habit = self._format_name(name)  #Вызываем наш метод-помощник
        if habit == '':
            return 'empty'
        elif habit in self.bad_habits:
            return 'already_exists'
        else:
            self.bad_habits.append(habit)
        return 'success'


    def show_all_habit(self):
        """Отображает все существующие привычки"""
        if self.bad_habits:
            all_habit = ', '.join(self.bad_habits)
            return all_habit
        return ''


    def delete_habit(self, name):
        """Удаляет созданную привычку"""
        habit = self._format_name(name)
        if habit in self.bad_habits:
            self.bad_habits.remove(habit)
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
                index = self.bad_habits.index(habit)
                self.bad_habits[index] = new_habit
                return 'success'
            else:
                return 'not_found'
        return 'empty'


bad_habits = []




def create_habit(name):
    """Создание новой привычки"""
    habit = name.strip().capitalize() # типовое форматирование привычки
    if habit == '':
        flag = 'empty'
        return flag
    elif habit in bad_habits:
        return 'already_exists'
    else:
        bad_habits.append(habit)
    return 'success'

 # and habit != ''

def show_all_habit():
    """Отображает все существующие привычки"""
    if bad_habits:
        all_habit = ', '.join(bad_habits)
        return all_habit
    return ''


def delete_habit(name):
    """Удаляет созданную привычку"""
    habit = name.strip().capitalize()
    if habit in bad_habits:
        bad_habits.remove(habit)
        return True
    return False


def edit_habit(name, new_name):
    """Изменяет название старой привычки на новую"""
    habit = name.strip().capitalize()
    new_habit = new_name.strip().capitalize()

    if new_name == '':
        return 'empty'
    elif new_habit in bad_habits:
        return 'already_exists'
    elif habit in bad_habits:
        index = bad_habits.index(habit)
        bad_habits[index] = new_habit
        return 'success'
    else:
        return 'not_found'
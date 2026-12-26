from colorama import Fore, Back, init
from habit import HabitManager


init(autoreset=True)


def handle_create_habit(name):
    """Отвечает за взаимодействие с пользователем при создании привычки"""
    formatted_name = name.strip().capitalize()
    is_created = manager.create_habit(name)
    if is_created == 'empty':
        print(Fore.RED + f'\t --- Название - "{formatted_name}" недоступно.')
    elif is_created == 'already_exists':
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка с названием - "{formatted_name}" уже существует.')
    else:
        print(Fore.GREEN + f'\t --- Название новой плохой привычки - "{formatted_name}".')

def format_delta(delta):
    """Переводит объект timedelta в читаемую строку на русском языке"""
    days = delta.days
    hours = delta.seconds // 3600
    minutes = (delta.seconds % 3600) // 60
    return f'{days} дн, {hours:02d} ч, {minutes:02d} м.'


def handle_show_habit():
    """Отвечает за взаимодействие с пользователем при отображении привычек"""
    result = manager.show_all_habit()
    if result:
        lines = []
        for key, value in result.items():
            lines.append(f'{key} - {format_delta(value)}')
        output = "\n".join(lines)
        print(f'\nВаши вредные привычки: \n{output}\n')
    else:
        print('\nУ вас пока нет плохих привычек!\n')


def handle_delete_habit(name):
    """Отвечает за взаимодействие с пользователем при удалении привычек"""
    formatted_name = name.strip().capitalize()
    is_delete = manager.delete_habit(name)
    if is_delete:
        print(Fore.RED + f'\t --- Привычка - "{formatted_name}", была удалена!')
    else:
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка - "{formatted_name}" не найдена!')

def handle_edit_habit(name, new_name):
    """Отвечает за взаимодействие с пользователем при редактировании привычек"""
    formatted_name = name.strip().capitalize()
    formatted_new_name = new_name.strip().capitalize()
    is_edit = manager.edit_habit(name, new_name)



    if is_edit == 'already_exists':
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка - "{formatted_new_name}" уже существует.')
    elif is_edit == 'success':
        print(Fore.GREEN + f'\t --- Привычка {formatted_name} была переименована в - {formatted_new_name}')
    elif is_edit == 'empty_name':
        print(Fore.RED + f'\t --- Название - "{formatted_new_name}" недоступно.')
    elif is_edit == 'not_found':
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка - "{formatted_name}" не найдена!')
    elif is_edit == 'empty':
        print(Fore.RED + f'\t --- Нет привычек = нечего редактировать.')

def handle_recurrence_habit(name):
    """Отвечает за взаимодействие с пользователем при сбрасывании времени у привычек"""
    formatted_name = name.strip().capitalize()
    is_recurrence = manager.recurrence_habit(name)
    if is_recurrence:
        print(Fore.RED + f'\t --- Привычка - "{formatted_name}", была сброшена!')
    else:
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка - "{formatted_name}" не найдена!')


def greeting_user():
    first_greeting = ('Добро пожаловать в Habit_Tracker - избавление от вредных привычек! '
                          'Начни сейчас и следи как быстро пропадёт привычка!\n')
    greeting = 'Привет, давай посмотрим, сколько ты уже держишься!\n'
    result = manager.show_all_habit()
    if not result:
        print(Fore.BLACK + Back.YELLOW + first_greeting)
    else:
        print(Fore.BLACK + Back.YELLOW + greeting)
        handle_show_habit()


if __name__ == "__main__":
    manager = HabitManager()
    greeting_user()


    while True:

        answer = input(Fore.CYAN + 'Выберите действие (c/create, r/read, u/update, d/delete, rc/recurrence) или e/exit: ').strip().lower()
        if answer in ('c', 'create'):
            habit = input(Fore.CYAN + 'Введите новую привычку: ')
            handle_create_habit(habit)
        elif answer in ('r', 'read'):
            handle_show_habit()
        elif answer in ('u', 'update'):
            if not manager.has_habits():
                print(Fore.RED + 'Нет привычек = нечего редактировать')
            else:
                result = manager.show_all_habit()
                output = "\n".join(f"- {k}" for k in result)
                print(f'Ваши привычки:\n{output}')
                old_habit = input(Fore.CYAN + 'Введите название старой привычки: ')
                new_habit = input(Fore.CYAN + 'Введите название новой привычки: ')
                handle_edit_habit(old_habit, new_habit)
        elif answer in ('d', 'delete'):
            if not manager.has_habits():
                print(Fore.RED + 'Нет привычек = нечего удалять')
            else:
                result = manager.show_all_habit()
                output = "\n".join(f"- {k}" for k in result)
                print(f'Ваши привычки:\n{output}')
                delete_habit = input(Fore.CYAN + 'Введите название привычки которую хотите удалить: ')
                handle_delete_habit(delete_habit)
        elif answer in ('rc', 'recurrence'):
            if not manager.has_habits():
                print(Fore.RED + 'Нет привычек = рецидив сделать не получиться')
            else:
                result = manager.show_all_habit()
                output = "\n".join(f"- {k}" for k in result)
                print(f'Ваши привычки:\n{output}')
                recurrence_habit = input(Fore.CYAN + 'Введите название привычки которую хотите сбросить: ')
                handle_recurrence_habit(recurrence_habit)
        elif answer in ('e', 'exit'):
            print(Fore.CYAN + 'До свидания!')
            break
        else:
            print(Fore.RED + '\t--- Неизвестная команда! Попробуйте ещё раз.')
from colorama import Fore, init
from habit import HabitManager

init(autoreset=True)
manager = HabitManager()

def handle_create_habit(name):
    """Отвечает за взаимодействие с пользователем при создании привычки"""
    formatted_name = name.strip().capitalize()
    is_created = manager.create_habit(formatted_name)
    if is_created == 'empty':
        print(Fore.RED + f'\t --- Название - "{formatted_name}" недоступно.')
    elif is_created == 'already_exists':
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка с названием - "{formatted_name}" уже существует.')
    else:
        print(Fore.GREEN + f'\t --- Название новой плохой привычки - "{formatted_name}".')

def handle_show_habit():
    """Отвечает за взаимодействие с пользователем при отображении привычек"""
    result = manager.show_all_habit()

    if result:
        print(f'\nВаши вредные привычки: {result}\n')
    else:
        print('\nУ вас пока нету плохих привычек!\n')

def handle_delete_habit(name):
    """Отвечает за взаимодействие с пользователем при удалении привычек"""
    formatted_name = name.strip().capitalize()
    is_delete = manager.delete_habit(formatted_name)

    if is_delete:
        print(Fore.RED + f'\t --- Привычка - "{formatted_name}", была удалена!')
    else:
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка - "{formatted_name}" не найдена!')

def handle_edit_habit(name, new_name):
    """Отвечает за взаимодействие с пользователем при редактировании привычек"""
    formatted_name = name.strip().capitalize()
    formatted_new_name = new_name.strip().capitalize()
    is_edit = manager.edit_habit(formatted_name,formatted_new_name)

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



while True:
    answer = input(Fore.CYAN + 'Выберите действие (creat, read, update, delete) или exit: ').strip().lower()
    if answer == 'creat':
        habit = input(Fore.CYAN + 'Введите новую привычку: ')
        handle_create_habit(habit)
    elif answer == 'read':
        handle_show_habit()
    elif answer == 'update':
        if not manager.has_habits():
            print(Fore.RED + 'Нет привычек = нечего редактировать')
        else:
            old_habit = input(Fore.CYAN + 'Введите название старой привычки: ')
            new_habit = input(Fore.CYAN + 'Введите название новой привычки: ')
            handle_edit_habit(old_habit, new_habit)
    elif answer == 'delete':
        if not manager.has_habits():
            print(Fore.RED + 'Нет привычек = нечего удалять')
        else:
            delete_habit = input(Fore.CYAN + 'Введите название привычки которую хотите удалить: ')
            handle_delete_habit(delete_habit)
    elif answer == 'exit':
        print(Fore.CYAN + 'До свидания!')
        break
    else:
        print(Fore.RED + '\t--- Неизвестная команда! Попробуйте ещё раз.')
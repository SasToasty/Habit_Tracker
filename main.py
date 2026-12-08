from colorama import Fore, init
from habit import create_habit, show_all_habit, delete_habit, edit_habit

init(autoreset=True) #автоматически сбрасывает цвет после каждого print(), поэтому писать код сброса вручную не нужно

def handle_create_habit(name):
    """Отвечает за взаимодействие с пользователем при создании привычки"""
    formatted_name = name.strip().capitalize()
    is_created = create_habit(formatted_name)
    if is_created == 'empty':
        print(Fore.RED + f'\t --- Название - "{formatted_name}" недоступно.')
    elif is_created == 'already_exists':
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка с названием - "{formatted_name}" уже существует.')
    else:
        print(Fore.GREEN + f'\t --- Название новой плохой привычки - "{formatted_name}".')

def handle_show_habit():
    """Отвечает за взаимодействие с пользователем при отображении привычек"""
    result = show_all_habit()

    if result:
        print(f'\nВаши вредные привычки: {result}\n')
    else:
        print('\nУ вас пока нету плохих привычек!\n')

def handle_delete_habit(name):
    """Отвечает за взаимодействие с пользователем при удалении привычек"""
    formatted_name = name.strip().capitalize()
    is_delete = delete_habit(formatted_name)

    if is_delete:
        print(Fore.RED + f'\t --- Привычка - "{formatted_name}", была удалена!')
    else:
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка - "{formatted_name}" не найдена!')

def handle_edit_habit(name, new_name):
    """Отвечает за взаимодействие с пользователем при редактировании привычек"""
    formatted_name = name.strip().capitalize()
    formatted_new_name = new_name.strip().capitalize()
    is_edit = edit_habit(formatted_name,formatted_new_name)

    if is_edit == 'already_exists':
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка - "{formatted_new_name}" уже существует.')
    elif is_edit == 'success':
        print(Fore.GREEN + f'\t --- Привычка {formatted_name} была переименована в - {formatted_new_name}')
    elif is_edit == 'empty':
        print(Fore.RED + f'\t --- Название - "{formatted_new_name}" недоступно.')
    elif is_edit == 'not_found':
        print(Fore.LIGHTYELLOW_EX + f'\t --- Привычка - "{formatted_name}" не найдена!')

handle_show_habit()

handle_create_habit("  ")

handle_show_habit()

handle_create_habit("алкоголь")
handle_create_habit("алкоголь")
handle_create_habit("СИГАРЕТЫ")
handle_create_habit("кАЗИНО")

handle_show_habit()

handle_delete_habit("алкоголь  ")
handle_delete_habit("алкоголь")

handle_show_habit()

handle_edit_habit("КАзино","лудомания")
handle_edit_habit("сигареты","лудомания")
handle_edit_habit("алкоголь","  ")

handle_show_habit()

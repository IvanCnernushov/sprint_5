import random
import string


def generate_email():
    """Генерация email в формате имя_фамилия_номер_когорты_3цифры@ya.ru"""
    first_name = "ivan"
    last_name = "chernyshov"
    cohort_number = "33"
    random_digits = ''.join(random.choices(string.digits, k=3))
    
    email = f"{first_name}_{last_name}_{cohort_number}_{random_digits}@ya.ru"
    return email


def generate_password(length=6):
    """Генерация пароля минимальной длины"""
    if length < 6:
        length = 6
    
    characters = string.ascii_letters + string.digits
    password = ''.join(random.choices(characters, k=length))
    return password


def generate_name():
    """Генерация имени"""
    return "Иван"
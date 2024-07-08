"""
HomeWork 22

"""


# Задание №1
import re

def validate_phone_number(phone_number):
    # Удаляем все символы, кроме цифр
    phone_number = re.sub(r'\D', '', phone_number)

    # Проверяем длину номера
    if len(phone_number) != 11:
        return "Неверная длина номера телефона"

    # Проверяем, начинается ли номер на 8 или +7
    if not re.match(r'^8|7', phone_number):
        return "Номер должен начинаться на 8 или +7"

    return "Номер телефона верный"

# Ввод номеров телефонов для проверки
phone_numbers = [
    "+77053183958",
    "+77773183958",
    "87773183958",
    "+(777)73183958",
    "+7(777)-731-83-58",
    "+7(777) 731 83 58"
]

# Проверка каждого номера телефона
for phone_number in phone_numbers:
    result = validate_phone_number(phone_number)
    print(f"Номер телефона: {phone_number}, Результат: {result}")

phone_number = input("Введите номер телефона: ")
result = validate_phone_number(phone_number)
print(result)


# Задание №2

# Программа для проверки надежности пароля

# Пользователь вводит пароль
password = input("Введите пароль: ")

# Проверяем длину пароля
if len(password) < 8:
    print("Пароль должен быть не менее 8 символов")
elif any(char.isspace() for char in password):
    print("Пароль не должен содержать пробелы")
elif not any(char.isupper() for char in password) or not any(char.islower() for char in password):
    print("Пароль должен содержать символы разных регистров (большие и маленькие)")
elif not any(char.isdigit() for char in password):
    print("Пароль должен содержать хотя бы одну цифру")
elif not any(char.isalnum() for char in password):
    print("Пароль должен содержать хотя бы один спецзнак")
else:
    print("Пароль надежный")


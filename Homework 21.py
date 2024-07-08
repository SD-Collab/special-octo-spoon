"""
Homework 21


- Палиндромы

"""


# является ли слово палиндромом?
def is_palindrome(word):
    word = word.lower()
    if word == word[::-1]:
        return True
    else:
        return False

# ввод пользователя
user_input = input("Введите слово, чтобы это оказалось палиндромом: ")
# Проверка
if is_palindrome(user_input):
    print(f"{user_input} - это палиндром")
else:
    print(f"{user_input} - это не палиндром")

"""
Ввести какие-нибудь слова, чтобы это оказалось палиндромом
"""
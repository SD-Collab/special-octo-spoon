# Не знаю как импортировать переменную cities_list из файла cities
from cities import cities_list

# Создаем пустой сет для городов
cities_set = set()

# Наполняем сет названиями городов из списка словарей
for city in cities_list:
    cities_set.add(city['city'])

# Объявляем цикл while
while True:
    # Пользовательский ввод
    user_input = input("Введите название города (или 'стоп' для завершения игры): ").lower()

    # Проверка на стоп
    if user_input == 'стоп':
        print("Вы проиграли, компьютер победил.")
        break

    # Проверка наличия города в сете
    if user_input not in cities_set:
        print("Такого города нет в списке или он уже был использован. Вы проиграли, компьютер победил.")
        break

    # Удаляем введенный город из сета
    cities_set.remove(user_input)

    # Получаем последнюю букву введенного города
    last_letter = user_input[-1]

    # Поиск города, который начинается на последнюю букву введенного города
    computer_choice = None
    for city in cities_set:
        if city[0] == last_letter:
            computer_choice = city
            break

    # Если компьютер не смог найти город, он проигрывает
    if computer_choice is None:
        print("Компьютер не смог найти город. Вы победили!")
        break

    # Удаляем выбранный компьютером город из сета
    cities_set.remove(computer_choice)
    print(f"Компьютер выбрал город {computer_choice}.")

# Объявляем победителя
if len(cities_set) % 2 == 0:
    print("Победил компьютер!")
else:
    print("Поздравляем, вы победили!")



def get_cities_set():
    cities = set()
    with open('cities.txt', 'r') as file:
        for line in file:
            cities.add(line.strip())
    return cities


# cities = get_cities_set()

# with open('cities.json', 'w') as json_file:
#     json.dump(list(cities), json_file, indent=4)

def load_cities_from_json():
    with open('cities.json', 'r') as json_file:
        cities = json.load(json_file)
        return set(cities)


# cities = load_cities_from_json()

def play_game():
    cities = load_cities_from_json()
    last_games = []

    for _ in range(5):
        city = random.choice(list(cities))
        print(f"The city is: {city}")
        last_games.append(city)

    with open('last_games.json', 'w') as last_games_file:
        json.dump(last_games, last_games_file, indent=4)

    with open('last_games.json', 'r') as last_games_file:
        last_games = json.load(last_games_file)
        print("Last 5 games results:")
        for game in last_games:
            print(game)
            

import json
from typing import List

def read_cities_from_json(file_name: str) -> List[str]:
    with open(file_name, 'r') as file:
        data = json.load(file)
    return data

def get_valid_cities(cities: List[str]) -> List[str]:
    valid_cities = [city for city in cities if city[0].isalpha()]
    return valid_cities

def get_next_city(current_city: str, cities: List[str]) -> str:
    valid_cities = get_valid_cities(cities)
    for city in valid_cities:
        if city.lower().startswith(current_city[-1].lower()):
            return city
    return ''

def main():
    cities = read_cities_from_json('cities.json')
    current_city = ''
    while True:
        if current_city == '':
            current_city = input('Enter a city: ')
        next_city = get_next_city(current_city, cities)
        if next_city == '':
            print('No valid city found. You win!')
            break
        print(f'Next city: {next_city}')
        current_city = next_city

if __name__ == '__main__':
    main()
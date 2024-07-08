import random
import json

def read_cities_from_file(file_path):
    with open(file_path, 'r') as file:
        cities = json.load(file)
    return cities

def get_last_letter(word):
    if word[-1].isalpha():
        return word[-1].lower()
    else:
        return word[-2].lower()

def get_valid_input(player_city, cities):
    player_city = player_city.lower()
    if player_city in cities:
        return player_city
    else:
        print("This city does not exist in the list. Please enter another city.")
        return None

def game():
    cities = read_cities_from_file('cities.json')
    used_cities = []
    player_turn = True

    while True:
        if player_turn:
            player_city = input("Enter a city name: ")
            player_city = get_valid_input(player_city, cities)
            if player_city is not None:
                used_cities.append(player_city)
                player_turn = False
        else:
            last_letter = get_last_letter(used_cities[-1])
            valid_cities = [city for city in cities if city[0] == last_letter and city not in used_cities]
            if valid_cities:
                computer_city = random.choice(valid_cities)
                print(f"Computer: {computer_city}")
                used_cities.append(computer_city)
                player_turn = True
            else:
                print("No valid cities left. Game over!")
                break

def main():
    game()

if __name__ == "__main__":
    main()
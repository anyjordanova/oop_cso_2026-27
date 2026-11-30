from animals import Animal, Dog
from datetime import date
import random as rand
from types import NotImplementedType

@staticmethod
def is_dog(a) -> str | NotImplementedType:
    if isinstance(a, Dog):
        # Check if dogs breed is in the stored breeds list
        if a.breed.lower() not in Dog.stored_breeds:
            print(f"Breed {a.breed} is not in the stored breeds list. Adding it now.")
            Dog.stored_breeds.append(a.breed)

        if a.name is None:
            return f"This dog has no name :( It is {a.calc_age()} years old and weights {a.weight} kg. It is a {a.breed} and has a {a.personality} personality."
        
        return a.name
    
    return NotImplemented

animal1 = Animal(date(2020, 5, 17), 10.5, "Fluffy")
animal2 = Animal(date(2019, 8, 25), 12.3)
animal3 = Animal(date(2021, 2, 10), 8.7, "Buddy")

animals = [animal1, animal2, animal3]

for i in range(0):
    animal_name = input(f"Enter the name of animal {i + 1}: ")
    animal_dob = input(f"Enter the date of birth of animal {i + 1} (YYYY-MM-DD): ")
    animal_weight = float(input(f"Enter the weight of animal {i + 1} (in kg): "))
    animal = Animal(date.fromisoformat(animal_dob), animal_weight, animal_name)
    animals.append(animal)
    
dog1 = Dog(date(2021, 3, 15), 20.0, "Labrador", "Max", "Friendly")
dog2 = Dog(date(2020, 7, 10), 15.5, "Labrador", "Buddy", "Playful")
dog3 = Dog(date(2019, 11, 5), 25.2, "German Shepherd", "Rocky", "Loyal")
dog4 = Dog(date(2022, 1, 20), 18.3, "Golden Retriever", "Charlie", "Gentle")

dogs = [dog1, dog2, dog3, dog4]

all_animals = animals
all_animals.extend(dogs)

rand.shuffle(all_animals)

print(f"all_animals: {all_animals}")

def display_dogs_only(animals_list: list[Animal | Dog]) -> None:
    for a in animals_list:
        if is_dog(a) is not NotImplemented:
            print(is_dog(a))
            
print("Dogs: ")
display_dogs_only(all_animals)

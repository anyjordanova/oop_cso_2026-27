from animals import Animal, Dog
from datetime import date
import random as rand
@staticmethod
def is_dog(animals_list:list[Animal]|list[Dog]) -> list[str]:
    for a in animals_list:
        if isinstance(a, Dog):
            # Check if dogs breed is in the stored breeds list
            if a.breed not in Dog.stored_breeds:
                print(f"Breed {a.breed} is not in the stored breeds list. Adding it now.")
                Dog.stored_breeds.append(a.breed)
    
    return Dog.stored_breeds

animal1 = Animal(date(2020, 5, 17), 10.5, "Fluffy")
animal2 = Animal(date(2019, 8, 25), 12.3)
animal3 = Animal(date(2021, 2, 10), 8.7, "Buddy")

animals = [animal1, animal2, animal3]

for i in range(2):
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

all_animals = [animals, dogs]
rand.shuffle(all_animals)

print(all_animals)
print(is_dog(all_animals))

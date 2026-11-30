from datetime import date


class Animal:

    def __init__(self, date_of_birth: date, weight: float, name: str | None = None):
        self.date_of_birth = date_of_birth
        self.weight = weight
        self.name = name

    def calc_age(self):
        return date.today() - self.date_of_birth

    def display(self):
        if self.name is None:
            return f"This animal has no name :( It is {self.calc_age()} years old and weights {self.weight} kg"

        return f"This animal is called {self.name}. It is {self.calc_age()} years old and weights {self.weight} kg"

    def __str__(self):
        return self.display()

    def __repr__(self):
        return f"Class {self.__class__.__name__}-(date_of_birth={self.date_of_birth}, weight={self.weight}, name={self.name})"

    def __eq__(self, other):
        if not isinstance(other, Animal):
            return NotImplemented

        if self.name != other.name:
            return False

        if self.date_of_birth != other.date_of_birth:
            return False

        if self.weight != other.weight:
            return False

        return True


class Dog(Animal):
    stored_breeds = ["labrador"]

    def __init__(self, date_of_birth: date, weight: float, breed: str, name: str | None = None,
                 personality: str | None = None):
        super().__init__(date_of_birth, weight, name)
        self.breed = breed
        self.personality = personality

    def display(self):
        if self.name is None:
            return f"This dog has no name :( It is {self.calc_age()} years old and weights {self.weight} kg. It is a {self.breed} and has a {self.personality} personality."
        return f"This dog is called {self.name}. It is {self.calc_age()} years old and weights {self.weight} kg. It is a {self.breed} and has a {self.personality} personality."

    def __str__(self):
        return self.display()

    def __repr__(self):
        return f"Class {self.__class__.__name__}-(date_of_birth={self.date_of_birth}, weight={self.weight}, breed={self.breed}, name={self.name}, personality={self.personality})"

    def __eq__(self, other):
        if not isinstance(other, Dog):
            return NotImplemented

        if self.breed != other.breed:
            return False

        if self.personality != other.personality:
            return False

        return super().__eq__(other)

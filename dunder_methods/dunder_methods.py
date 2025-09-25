class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __add__(self, other):
        return self.age + other.age


dog1 = Animal("Kelly", 5)
dog2 = Animal("Pole", 8)

print(dog1 + dog2)

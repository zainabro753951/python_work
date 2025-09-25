# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def show_info(self):
#         print(f"Your dogs name is {self.name} and age is {self.age}")


# my_dog = Dog(name="kelly", age=8)
# my_dog2 = Dog(name="Tommy", age=6)
# my_dog3 = Dog(name="Kanta", age=9)
# my_dog.show_info()
# my_dog2.show_info()
# my_dog3.show_info()

"""Simple Task"""


# class Restaurant:

#     def __init__(self, restaurant_name, cuisine_type):
#         self.restaurant_name = restaurant_name
#         self.cuisine_type = cuisine_type

#     def describe_restaurant(self):
#         print(
#             f"Welcome to our ordinary restaurant {self.restaurant_name} with { self.cuisine_type}"
#         )

#     def open_restaurant(self):
#         print(f"The {self.restaurant_name} is open now:")


# zain_res = Restaurant("Zain Kaffee", "Food Restaurant")
# print(zain_res.restaurant_name)
# print(zain_res.cuisine_type)

# zain_res.describe_restaurant()
# zain_res.open_restaurant()


# class Animal:
#     @classmethod
#     def init(cls, name, age):
#         cls.name = name
#         cls.age = age


# my_dog = Animal()
# my_dog.init("Park", 5)
# print(my_dog.name)


# class Calculator:
#     @classmethod
#     def addition(cls, num_1, num_2):
#         return num_1 + num_2

#     @classmethod
#     def substraction(cls, num_1, num_2):
#         return num_1 - num_2

#     @classmethod
#     def multiplication(cls, num_1, num_2):
#         return num_1 * num_2

#     @classmethod
#     def division(cls, num_1, num_2):
#         return num_1 / num_2

#     @classmethod
#     def power(cls, num, power):
#         return num**power


# my_cal = Calculator()
# addition = my_cal.addition(45, 78)
# mul = my_cal.multiplication(45, 78)
# subs = my_cal.substraction(45, 78)
# divs = my_cal.division(450, 78)
# power = my_cal.power(450, 78)

# print(
#     f"Addition: {addition}\nSubstraction: {subs}.\nMultiplication: {mul}.\nDivision: {divs}.\nPower: {power}"
# )


# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def show_info(self):
#         print(f"Info of Animal name: {self.name}, age: {self.age}")


# class Human(Animal):
#     def __init__(self, name, age, father_name, cast, date_of_birth):
#         super().__init__(name, age)
#         self.father_name = father_name
#         self.cast = cast
#         self.date_of_birth = date_of_birth

#     def show_info(self):
#         print(
#             f"Info Of Human name: {self.name}, age: {self.age}, father's_name: {self.father_name}, cast: {self.cast}, date of birth: {self.date_of_birth}"
#         )


# my_dog = Animal("Kelly", 5)
# me = Human("Zain Abro", 21, "Ghullam Abbas", "Abro", "9-2-2004")
# my_dog.show_info()
# me.show_info()


class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 54

    def update_served(self, number_served):
        if number_served > self.number_served:
            self.number_served = number_served
        else:
            print("You can not roll back number of served")

    def increament_served(self, number_served=1):
        self.number_served += number_served


restuarant = Restaurant("Zain Caffe", "Food Restaurant")
restuarant.increament_served()
restuarant.increament_served()

restuarant.update_served(150)
print(restuarant.number_served)

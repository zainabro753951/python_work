# import copy
# score = {
#     "player1": {"retries": 0, "winning_games": 0},
#     "player2": {"retries": 0, "winning_games": 0},
# }
# my_list = ["name", "age", "role", "area"]
# my_value = ["Zain Abro", 18, "Top", "Tando Muhammad Khan"]
# newDict = dict(zip(my_list, my_value))


# print(newDict)


# score2 = copy.deepcopy(score)

# score2['player1']['retries'] = 1

# print(score.get('player1'))

# for idx, item in enumerate(score.items()):
#   print(idx, item[1])

# my_list = ["hello", 45, 48, 95, 15]

# for key, item in enumerate(my_list):
#   print(key)

# string = "  Hello this is new string  "
# string = string.strip()
# print(string)

guests = ["Aman", "Zain", "Zain", "Owais", "Muslim", "Zain"]

# List Methods
# guests.append("Hassan")
# guests.insert(1, "Sumiaya")
# del guests[0]
# deletedItem = guests.pop(-1)
# removeAble = "Zain"
# guests.remove(removeAble)
# print(guests)

# List Sorting
# guests.sort(reverse=True)
# new_guests = sorted(guests, reverse=True)
# guests.reverse()
# print(guests)
# print(guests[5])

# for guest in guests:
#     print(f"This is my guest {guest}")
# print(f"Thank your all my {guest}")

# fast_foods = ["Pizza", "Burgur", "Roll", "Zingar", "Piece"]

# for food in fast_foods:
#     print(f"This {food} is my favroite food!")

# print(f"I have {len(fast_foods)} favoirte foods")

# animales = ["Lion", "Tiger", "Monkey", "Panda", "Cheetah", "Leopard"]

# for animale in animales:
#     print(f"Such as a {animale} would make a great pet!")

# list[]
# set{1, 2}
# dict{"key": "value"}
# tuple()

# new_dict = {}
# num_lists = list(range(1, 101))
# for num in num_lists:
#     new_dict[num] = num

# print(new_dict)

# new_lists = [45, 179, 14, 14, 45, 95, 75, 95]

# common_counts = {}
# different_value = []


# def sep_unique_value(new_list):
#     for item in new_list:
#         common_counts[item] = common_counts.get(item, 0) + 1

#     for key, diff in common_counts.items():
#         if diff > 1:
#             different_value.append(key)


# sep_unique_value(new_lists)
# print(different_value)

# square1 = list(range(1, 11))
# square2 = []

# for num in range(1, 11):
#     square2.append(num)

# print(square1)
# print(square2)

# even = []
# odd = []

# for num in range(1, 1000001):
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)

# print(even)
# print(odd)

nums = [
    1,
    451,
    485,
    78,
    48,
    53,
    48,
    35,
    888,
    48,
    68,
    48,
    35,
    48,
    32,
    843,
    53,
    48,
    35,
    48,
    35,
    15,
    35,
    4,
    8,
    9,
    3,
    37,
    45,
    45,
    45,
    35,
    545,
    45,
    45,
    45,
    1,
    515,
    48,
    45,
]

print(sum(nums))
print(max(nums))
print(min(nums))


item_count = {}

repeated_item = []


# def check_reapted_item(List):
#     for item in List:
#         item_count[item] = item_count.get(item, 0) + 1

#     for key, value in item_count.items():
#         if value > 1:
#             repeated_item.append(key)


# check_reapted_item(nums)
# print(repeated_item)

# cubes = [value**3 for value in range(1, 101)]
# print(cubes)


# nums = list(range(1, 21))

# for num in nums:
#     print(num)

# names = [
#     "Aman",
#     "Zain",
#     "Muslim",
#     "Owais",
#     "Hassn",
#     "Sumiaya",
#     "Abbas",
#     "Shivam",
#     "Arham",
#     "Haseeb",
# ]

# new_names = names[:]

# new_names.append("Muskan")
# new_names.append("Mahnoor")
# new_names.append("Qulsoom")
# new_names.append("Kubra")
# print(names)
# print(new_names)

# dimenssions = (300,)
# print(type(dimenssions))

# string = "Zain"
# reversed_str = ""
# for char in range(len(string) - 1, -1, -1):
#     reversed_str += string[char]

# print(reversed_str)

# a = [45, 8, 5, 9, 6, 5, 8, 5, 5, 1, 4, 4]
# for b in range(len(a)):
#     print(b)


# list[]
# set{1, 2}
# dict{"key": "value"}
# tuple()


# a = [15, 78, 58, 45, 45, 59, 48, 35, 48, 35, 78, 35, 48, 95, 45, 85, 75, 95]
# c = a[0]
# e = a[0]
# d = a[0]
# for b in a:
#     if b > c:
#         e = c
#         c = b
#     elif b < d:
#         d = b

# print(c)
# print(e)
# print(d)

# new_list = [1, 5, 2, 4, 3, 6]
# new_list.sort(reverse=True)
# print(new_list)

# new_set = {1, 1, 2, 2, 5, 5, 6, 8, 8, 9}
# print(new_set)

# num = "45.85"
# print(int(float(num)))


# new_tuple = (1, 2, 3, 4, 5, 6, 7, 8, 5, 3)
# sorted_tuple = new_tuple.index(5)
# print(sorted_tuple)

new_dict = {"name": "Zain Abro"}
# print(new_dict)
# delted_item = new_dict.pop("name")
# print(new_dict)
# print(delted_item)


# my_list = [1, 5, 8, 54, 5, 1, 5, 2, 5, 8, 5, 4]
# common_count = {}
# common_values = []


# def print_common_values(new_list):
#     for item in new_list:
#         common_count[item] = common_count.get(item, 0) + 1

#     for key, item in common_count.items():
#         if item > 1:
#             common_values.append(key)

# prompt = "\nTell me something, and I will repeat it back to you:"
# prompt += "\nEnter 'quit' to end the program"

# message = ""
# while message != "quit":
#     print("hello")
#     message = input(prompt)
#     print(message)

# num = int(input("Enter a number to divide by 10:> "))

# try:
#     print(10 / num)
# except Exception as error:
#     print(f"\nSorry there is an error:> {error}")

# print("Thank for using this")

# age = int(input("Enter your age:> "))

# try:
#     if age < 10 or age > 18:
#         raise ValueError("your age must bhi under 10 to 18")
#     else:
#         print("Welcom back to our club")
# except Exception as error:
#     print(f"An error occur as {error}")

# print("clud is oppeninig soon")

# new_dicts = {
#     "name": "Zain Abro",
#     "cast": "Abro",
#     "age": 18,
#     "date_of_birth": "09-2-2004",
#     "eye_color": "Brown",
#     "height": "6.5f",
# }

# print(new_dict.get("weight", "weight is not provided"))

# print("\nZain Abro bio data")
# for data in new_dicts.items():
#     print(data)

# users = ["Zain", "Aman", "Admin", "Hassan"]
# for user in users:
#     if user.lower() == "admin":
#         print(f"Hello {user}, would you like to see status report.")
#     else:
#         print(f"Hello {user}, thank you for logging again")

# try:
#     r = open(r"new_file/exp.py", "w")
#     r.write(
#         """users = ["Zain", "Aman", "Admin", "Hassan"]
# for user in users:
#     if user.lower() == "admin":
#         print(f"Hello {user}, would you like to see status report.")
#     else:
#         print(f"Hello {user}, thank you for logging again") """
#     )
#     r.close()
# except Exception as error:
#     print(f"An error is occur as {error}")


# odd = [i for i in range(1, 101, 2)]
# print(odd)

# dic = {i: i**2 for i in range(1, 11, 2)}
# print(dic)

# bouble = lambda a: int(a + a)

# print(bouble(1))

# l = [x for x in range(1, 21)]
# evens = list(filter(lambda x: x % 2 == 0, l))
# print(evens)

# squares = [x**2 for x in range(1, 21)]
# print(squares)

# fruits = ["apple", "banana", "avocado", "grape", "apricot"]
# start_with_a = list(filter(lambda a: a.startswith("a"), fruits))
# print(start_with_a)

# nums = [x for x in range(1, 31)]
# filtered_nums = list(filter(lambda num: num % 3 == 0 and num % 5 != 0, nums))
# print(filtered_nums)

lists = [
    [
        {"Name": "Zain Abro", "Age": 18, "Cast": "Abro", "City": "Tando Muhammad Khan"},
        {"Name": "Aman Abro", "Age": 19, "Cast": "Abro", "City": "Tando Muhammad Khan"},
    ],
    [
        {
            "Name": "Muslim Abro",
            "Age": 14,
            "Cast": "Abro",
            "City": "Tando Muhammad Khan",
        },
        {
            "Name": "Hassan Abro",
            "Age": 15,
            "Cast": "Abro",
            "City": "Tando Muhammad Khan",
        },
    ],
    [
        {
            "Name": "Owais Abro",
            "Age": 16,
            "Cast": "Abro",
            "City": "Tando Muhammad Khan",
        },
        {
            "Name": "Zaid Ahmed",
            "Age": 15,
            "Cast": "Abro",
            "City": "Tando Muhammad Khan",
        },
    ],
]

single_list = [li for sublist in lists for li in sublist]

for li in single_list:
    print("Your users data:\n")
    for key, value in li.items():
        print(f"{key}: {value}")

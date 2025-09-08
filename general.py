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

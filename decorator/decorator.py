# def decorator(fnc):
#     def wrapper(name):
#         print("Welcome back to our website.")
#         fnc(name)
#         print("What do you do in our website.")

#     return wrapper


# @decorator
# def greetings(name):
#     print(f"\tHello How are you {name}.")


# greetings("Zain Abro")

import time


def timer(fnc):
    def wrapper():
        start = time.time()
        fnc()
        end = time.time()
        print(f"{fnc.__name__} executed in {end - start:.4f}")

    return wrapper


@timer
def slow_sleep():
    time.sleep(5)
    print("Done Sleep.")


slow_sleep()


def all_sum(*args):
    sum = 0
    for i in args:
        sum += i
    return sum


print(all_sum(1, 5, 8, 56, 4, 8, 5, 8, 8, 5))

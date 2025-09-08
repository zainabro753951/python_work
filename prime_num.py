nums = int(input("Enter your number to check this is prime or not:> "))
num_of_divisor = []


def find_num_of_divisor(nums):
    for num in range(1, nums + 1):
        if nums % num == 0:
            num_of_divisor.append(num)


find_num_of_divisor(nums)


if len(num_of_divisor) == 2 and num_of_divisor[0] == 1 and num_of_divisor[1] == nums:
    print(f"{nums} is a prime number")
else:
    if nums == 1:
        print(f"{nums} is not prime number and also not composite number")
    else:
        print(f"{nums} is not prime number but this is composite number")

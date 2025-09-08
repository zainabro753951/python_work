nums = int(input("Enter your number to check that this is perfact num or not:> "))
num_of_divisors = []
for num in range(1, nums):
    if nums % num == 0:
        num_of_divisors.append(num)

sum_of_divisors = sum(num_of_divisors)
perfact_num = None
if sum_of_divisors == nums:
    perfact_num = nums

if perfact_num:
    print(f"{perfact_num} is perfact number.")
else:
    print(f"{nums} is not perfact number.")

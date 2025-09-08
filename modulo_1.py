num = int(input("Enter your number to check that in which modulo is this number:> "))

if num % 4 == 1:
    print("This number is 1 (modulo 4)")
elif num % 4 == 3:
    print("This number is 3 (modulo 4)")
else:
    print("This number is not 1 (modulo 4) nor 3 (modulo 4)")

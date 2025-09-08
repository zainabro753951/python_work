temp = int(input("Enter temprature:> "))
unit = input("Is this in Celsius or Fahrenheit? (C/F): ").upper()


def cels_to_far(cels):
    f = (cels * 9 / 5) + 32
    return f


def far_to_cels(far):
    c = (far - 32) * 5 / 9
    return c


if unit == "C":
    far = cels_to_far(temp)
    print(f"{temp}C Celsius in {far}F Fahrenheit")
elif unit == "F":
    cels = far_to_cels(temp)
    print(f"{temp}F Fahrenheit in {cels}C Celsius")
else:
    print("Invalid Unit")

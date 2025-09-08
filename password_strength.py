password = input("Enter your strong password:> ")
total_strength = 5
strength = 0
feedback = []

if len(password) >= 8:
    strength += 1
else:
    feedback.append("Password should be at least 8 characters long.")

if any(char.isdigit() for char in password):
    strength += 1
else:
    feedback.append("Password should contain at least one digit.")

if any(char.isupper() for char in password):
    strength += 1
else:
    feedback.append("Password should contain at least one capital letter.")


if any(char.islower() for char in password):
    strength += 1
else:
    feedback.append("Password should contain at least one lowercase letter.")

if any(char in "!@#$%^&*()" for char in password):
    strength += 1
else:
    feedback.append("Password should contain at least one special character.")


# Display result of strength password
strength_percent = (strength / total_strength) * 100
if strength == 5:
    print(f"Strong password {strength_percent}%!")
elif strength >= 3:
    print(f"Medium strength password {strength_percent}%.")
else:
    print(f"Weak password {strength_percent}%!")

if feedback:
    print("suggestion for feedback:")
    for sugesstion in feedback:
        print(sugesstion)

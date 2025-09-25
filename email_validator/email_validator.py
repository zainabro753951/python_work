email = input("Enter your email:> ")


def check_dotted(email):
    # safe check if '.' exists
    if "." not in email:
        return False
    last_dot_idx = email.rfind(".")
    email_without_dot_com = email[:last_dot_idx]
    return "." in email_without_dot_com


def validate_email(email):
    is_cap = any(char.isupper() for char in email)
    is_spaced = " " in email
    is_dotted = check_dotted(email)
    # safer check for last dot (basic .com/.net etc)
    is_last_dot = len(email.split(".")) > 1 and email.rfind(".") >= len(email) - 4
    is_special_char = any(sp in email for sp in "%&#$")

    # ✅ fix percentage calculation
    score = (
        (not is_cap)
        + (not is_spaced)
        + (not is_dotted)
        + is_last_dot
        + (not is_special_char)
    )
    percent = (score / 5) * 100  # 0–100%

    # warnings
    if is_cap:
        print("⚠️ Email contains capital letters. Avoid capital letters!")
    if is_spaced:
        print("⚠️ Email contains spaces. Remove them!")
    if is_dotted:
        print("⚠️ Email contains extra dots. Avoid extra dots except the last one!")
    if not is_last_dot:
        print("⚠️ Email is missing a valid ending like .com, .net etc!")
    if is_special_char:
        print("⚠️ Email contains special characters (%&#$). Remove them!")

    print(f"✅ Your email is {percent:.0f}% correct")


validate_email(email)

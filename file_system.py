from pathlib import Path

current_dir = Path("")
all_entries = [item for item in current_dir.rglob("*")]


def show_current_files(all_entries):
    all_files_with_nums = []
    filtered = [
        f for f in all_entries if ".git" not in str(f) and "__pycache__" not in str(f)
    ]
    for idx, file in enumerate(filtered):
        if ".git" in str(file) or "__pycache__" in str(file):
            continue
        else:
            all_files_with_nums.append((idx, file))
            print(f"{'\n' if idx == 1 else ""}{idx}. {file} ")
    return all_files_with_nums


def read_file(file):
    with open(file) as content:
        print(content.read())


def write_file(file, data):
    with open(file, "w") as write_file:
        write_file.write(data)
    return [item for item in current_dir.rglob("*")]


while True:
    print("Welcome back to our app")
    print("1. Read files in your current directory.")
    print("2. Write files in your current directory.")
    print("3. Update files in your current directory.")

    try:
        user_choice = int(input("Select a file to read (1/3):> "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if user_choice == 1:
        all_files_with_nums = show_current_files(all_entries)
        try:
            user_input = int(
                input(f"Enter your choice file (1/{len(all_files_with_nums)}):> ")
            )
        except ValueError:
            print("Please enter a valid number!")
            continue

        for num, file in all_files_with_nums:
            if user_input == num:
                read_file(file)
                input("Press Enter to continue ")

    elif user_choice == 2:
        file_name = input("Enter your file name with extension:> ")
        file_data = input(f"Enter your data in file {file_name}:> ")
        all_entries = write_file(file_name, file_data)

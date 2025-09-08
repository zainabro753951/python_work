from tabulate import tabulate

user_table = []
columns = []


def add_column(kyes_list):
    global columns
    columns = kyes_list
    print("Columns added succcessfully!")


def add_data(data_lists):
    global user_table, columns

    if not columns:
        print("⚠️ Please add columns first!")
        return

    if len(data_lists) != len(columns):
        print("⚠️ Data does not match number of columns!")
        return

    row = dict(zip(columns, data_lists))
    user_table.append(row)
    print("✅ Data added successfully:", row)


def show_data():
    print(tabulate(user_table, headers="keys", tablefmt="pretty"))


while True:
    print("Welcome back to our data entry app")
    print("1. Create users table")
    print("2. View users table")

    user_input = int(input("Enter your choice:> "))

    if user_input == 1:
        print("1. Add Column")
        print("2. Add Data")
        user_choice = int(input("Enter your choice:> "))

        if user_choice == 1:
            print("hello")
            key = input(
                "Enter your multiple column name with spaces or commo (key,key,key):> "
            )
            kyes_list = []
            if "," in key:
                kyes_list = key.split(",")
            add_column(kyes_list)
        elif user_choice == 2:
            data = input(
                "Enter your multiple columns data with spaces or commo (data,data,data):> "
            )
            data_lists = []
            if "," in data:
                data_lists = data.split(",")
            add_data(data_lists)
    elif user_input == 2:
        show_data()

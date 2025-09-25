from bank_accounts import *

# All Acounts stored in
accounts = {}

is_continue = True

while is_continue:
    print("Welcome back to our Bank of Sindh")

    print("1. Create your account")
    print("2. Login your account")
    print("3. Delete your account")

    user_choice = int(input("Enter your choice (1/3):> "))

    match user_choice:
        case 1:
            acc_name = input("Enter your account name:> ")
            initial_amount = int(input("Enter your inital amount in dollers:> "))

            accounts[acc_name] = BankAccount(initial_amount, acc_name)

        case 2:
            acc_name = input("Enter your account name:> ")

            if acc_name in accounts:
                logged_in = acc_name

                while logged_in:
                    print(f"{logged_in.title()} welcome back to our Bank of Sindh")
                    print("1. Deposit your amount.")
                    print("2. Withdraw your amount.")
                    print("3. Transfer your amount.")
                    print("4. Check your amount.")
                    print("5. Logout")

                    user_choice = int(input("Enter your choice (1/4):> "))
                    user_acc = accounts[logged_in]

                    match user_choice:
                        case 1:
                            deposit_ammount = int(input("Enter your deposit amount:> "))
                            user_acc.deposit(deposit_ammount)
                            print(
                                f"\n{deposit_ammount} has been deposited in your account!"
                            )
                        case 2:
                            withdraw_amount = int(
                                input("Enter your amount to withdraw:> ")
                            )
                            user_acc.withdraw(withdraw_amount)
                            print(
                                f"{withdraw_amount} amount is withdrawed by your account!"
                            )
                        case 3:
                            user_transfer = input(
                                "Enter the username which you want to transfer money:> "
                            )

                            if not user_transfer in accounts:
                                print("This account is not been created!")

                            money_transfer = int(
                                input(f"Enter your amount to send {user_transfer}:> ")
                            )
                            user_trans_acc = accounts[user_transfer]
                            user_acc.withdraw(money_transfer)
                            user_trans_acc.deposit(money_transfer)
                            print(f"\nMoney successfully transfered")

                        case 4:
                            user_acc.check_amount()
                        case 5:
                            logged_in = ""
                            print("You have been successfully log out.")

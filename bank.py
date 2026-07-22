Account_balance = 40000
while True:
    print("\n=== BANK MENU ===")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose your option: ")

    if choice == "1":
        print(f"Your current balance is #{Account_balance}")

    elif choice == "2":
        amount = float(input("Enter your amount: #"))

        if amount > 0:
            Account_balance += amount
            print("Deposit Successful!!!")
            print(f"Your current balance is #{Account_balance}")
        else:
            print("Invalid amount")

    elif choice == "3":
        amount = float(input("Enter your amount: #"))

        if amount <= 0:
            print("Invalid amount")
        elif amount > Account_balance:
            print("Insufficient balance")
        else:
            Account_balance -= amount
            print("Withdrawal Successful!!!")
            print(f"Your current balance is #{Account_balance}")

    elif choice == "4":
        print("Thanks for banking with us.")
        break

    else:
        print("Invalid option")
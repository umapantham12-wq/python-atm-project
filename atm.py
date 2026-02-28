print("Welcome to ABC Bank!!")

pin = "5678"
chances = 3
balance = 50000

while chances > 0:
    user_pin = input("Please enter the 4 digit PIN: ").strip()

    if not (user_pin.isdigit() and len(user_pin) == 4):
        print("Please enter a valid 4 digit PIN")
        continue

    if user_pin != pin:
        chances -= 1
        print("Wrong PIN number")
        print(f"You have {chances} chances left")

    else:
        print("Login successful!")

        while True:
            print("\n----- ATM MENU -----")
            print("B : Check Balance")
            print("D : Deposit")
            print("W : Withdraw")
            print("E : Exit")

            choice = input("Select an option: ").strip().upper()

            if choice == "B":
                print(f"Your total balance is Rs.{balance}")

            elif choice == "D":
                amount = int(input("Enter amount to deposit: "))
                balance += amount
                print(f"Deposited Rs.{amount}")
                print(f"Updated balance Rs.{balance}")

            elif choice == "W":
                amount = int(input("Enter amount to withdraw: "))
                if amount <= balance:
                    balance -= amount
                    print(f"Withdrawn Rs.{amount}")
                    print(f"Updated balance Rs.{balance}")
                else:
                    print("Insufficient balance")

            elif choice == "E":
                print("Thank you for using ABC Bank!!")
                exit()

            else:
                print("Invalid option")
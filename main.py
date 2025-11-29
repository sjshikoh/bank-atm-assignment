from bank_atm.atm import ATM
from bank_atm.account import Account
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    atm = ATM()

    # Create some initial accounts if none exist
    if not atm.accounts:
        print("No accounts found. Creating some sample accounts...")
        atm.add_account(Account("123456789", "1234", 1000.00))
        atm.add_account(Account("987654321", "4321", 500.00))
        print("Sample accounts created.")

    while True:
        clear_screen()
        print(f"Welcome to {atm.bank_name}!")
        account_number = input("Please insert your card (enter account number) or type 'exit' to quit: ")

        if account_number.lower() == 'exit':
            break

        if atm.insert_card(account_number):
            for _ in range(3):  # 3 attempts for PIN
                pin = input("Enter your PIN: ")
                if atm.enter_pin(pin):
                    clear_screen()
                    print(f"Welcome, Account {account_number}!")
                    while True:
                        print("\nATM Menu:")
                        print("1. Check Balance")
                        print("2. Deposit")
                        print("3. Withdraw")
                        print("4. Logout")
                        choice = input("Enter your choice: ")

                        if choice == '1':
                            balance = atm.check_balance()
                            print(f"Your current balance is: ${balance:.2f}")
                            input("Press Enter to continue...")
                        elif choice == '2':
                            try:
                                amount = float(input("Enter amount to deposit: "))
                                if atm.deposit(amount):
                                    print(f"Successfully deposited ${amount:.2f}. New balance: ${atm.check_balance():.2f}")
                                else:
                                    print("Deposit failed. Amount must be positive.")
                            except ValueError:
                                print("Invalid amount.")
                            input("Press Enter to continue...")
                        elif choice == '3':
                            try:
                                amount = float(input("Enter amount to withdraw: "))
                                if atm.withdraw(amount):
                                    print(f"Successfully withdrew ${amount:.2f}. New balance: ${atm.check_balance():.2f}")
                                else:
                                    print("Withdrawal failed. Insufficient funds or invalid amount.")
                            except ValueError:
                                print("Invalid amount.")
                            input("Press Enter to continue...")
                        elif choice == '4':
                            atm.logout()
                            print("Logged out. Please take your card.")
                            input("Press Enter to continue...")
                            break
                        else:
                            print("Invalid choice. Please try again.")
                            input("Press Enter to continue...")
                    break # Break from PIN loop after successful login and logout
                else:
                    print("Incorrect PIN. Please try again.")
            else:
                print("Too many incorrect PIN attempts. Your card has been retained.")
                input("Press Enter to continue...")
        else:
            print("Invalid account number. Please try again.")
            input("Press Enter to continue...")

    print("Thank you for using the ATM!")


if __name__ == "__main__":
    main()

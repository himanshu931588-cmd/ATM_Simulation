from balance import check_balance
from withdraw import make_withdrawal
from deposit import make_deposit
from statement import display_statement

def main():
    balance = 10000.0  # Starting balance (10,000 Rupees)
    mini_statement = [] 

    print("Namaste! Apna Bank ATM mein aapka swagat hai.")

    while True:
        print("\n=== Main Menu ===")
        print("1. Check Balance")
        print("2. Cash Withdrawal")
        print("3. Cash Deposit")
        print("4. Mini Statement")
        print("5. Cancel / Exit")

        choice = input("Kripya apna option select karein (1-5): ")

        if choice == '1':
            check_balance(balance)
        elif choice == '2':
            balance = make_withdrawal(balance, mini_statement)
        elif choice == '3':
            balance = make_deposit(balance, mini_statement)
        elif choice == '4':
            display_statement(mini_statement)
        elif choice == '5':
            print("Dhanyawad! Apna Bank ATM use karne ke liye shukriya. Please remove your card.")
            break
        else:
            print("Galat option! Kripya 1 se 5 ke beech mein option chune.")

if __name__ == "__main__":
    main()

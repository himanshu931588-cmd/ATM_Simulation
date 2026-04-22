def make_deposit(balance, mini_statement):
    try:
        amount = float(input("Cash Deposit amount enter karein: Rs. "))
        if amount <= 0:
            print("Invalid amount. Kripya sahi amount daalein.")
        else:
            balance += amount
            mini_statement.append(f"Cash Deposit: Rs. {amount}")
            print(f"Transaction Successful! Cash deposit ho gaya hai: Rs. {amount}")
    except ValueError:
        print("Kripya sirf numbers enter karein.")
    return balance

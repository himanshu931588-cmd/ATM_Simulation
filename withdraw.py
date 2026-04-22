def make_withdrawal(balance, mini_statement):
    try:
        amount = float(input("Cash Withdrawal amount enter karein: Rs. "))
        if amount <= 0:
            print("Invalid amount. Kripya sahi amount daalein.")
        elif amount > balance:
            print("Insufficient Balance! Aapke account me itba balance nahi hai.")
        else:
            balance -= amount
            mini_statement.append(f"Cash Withdrawal: Rs. {amount}")
            print(f"Transaction Successful! Please collect your cash: Rs. {amount}")
    except ValueError:
        print("Kripya sirf numbers enter karein.")
    return balance

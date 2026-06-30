Balance = 5000
Password = 1234

PIN = int(input(" enter your password "))

if PIN == Password:
    print(" choose the process ")
    process = input(" enter the process (check balance or withdraw): ").strip().lower()
    if process == "check balance":
        print(f" your balance = {Balance:,}")
    elif process == "withdraw":
        value = int(input(" How many amount to be withdraw ? "))
        if value <= Balance:
            Balance = Balance - value
            print(f" the operation was succesful ,your current balance = {Balance:,}")
        else:
            print(" sorry! ,your balance is insufficient ")
    else:
        print(" process not available ")
else:
    print(" sorry! ,incorrect PIN  the transaction was rejected ")
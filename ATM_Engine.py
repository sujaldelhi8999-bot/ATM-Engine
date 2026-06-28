Balance = int(input("enter the balance : "))
withdrawl = int(input("enter the withdrawl amount : "))

atm_limit = 10000

status = "NOT DECIDED"
remaining_bal = Balance

trans_type = "NO TRANSACTION"

if Balance < 0:
    status = "INVALID BALANCE"

else:
    if withdrawl <= 0:
        status = "INVALID AMOUNT"

    elif withdrawl % 100 != 0:
        status = "AMOUNT MUST BE MULTIPLE OF 100"

    elif withdrawl > atm_limit:
        status = "OUT OF LIMIT"

    elif withdrawl > Balance:
        status = "INSUFFICENT BALANCE"

    else:
        status = "SUCCESFUL"
        remaining_bal = Balance - withdrawl


if status == "SUCCESFUL":
    if withdrawl <= 1000:
        trans_type = "SMALL WITHDRAWL"

    elif withdrawl <= 5000:
        trans_type = "NORMAL WITHDRAWL"

    elif withdrawl <= 10000:
        trans_type = "LARGE WITHDRAWL"


if status == "SUCCESFUL":
    if Balance < 0:
        status = "TRANSACTION STATE CORRUPTED"

    elif withdrawl > Balance:
        status = "TRANSACTION STATE CORRUPTED"

    elif withdrawl > atm_limit:
        status = "TRANSACTION STATE CORRUPTED"

    elif remaining_bal < 0:
        status = "TRANSACTION STATE CORRUPTED"


print("Balance :", Balance)
print("withdrawl amount:", withdrawl)
print("transaction status :", status)

if status == "SUCCESFUL":
    print("Remaining balance :", remaining_bal)
    print("Transaction type :", trans_type)
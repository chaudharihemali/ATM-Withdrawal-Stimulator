account_balance=5000
user=int(input("Enter withdrawl amount:"))
if user<=account_balance:
    print("Withdraw successfully!")
else:
    print("Insufficient balance")
remaining_balance=account_balance-user
print("Remaining Balance:",remaining_balance)
#Problem : ATM Withdrawal Simulator
#Create a mini ATM system. Conditions: PIN must match; Withdrawal amount
#must be multiple of 100; Balance should be sufficient; Minimum balance after
#withdrawal should be ₹1000. Display transaction status
'''
simulate ATM System
1. correct pin is required
2.withdraw only if sufficient balance is available
initial balance = 5000
                        pin check
                           |
                        Balance check
                           |
                       with draw the amount

'''
balance = 10000
pin = input()
if pin == 123:
    amount=int(input("Enter the pin"))
    if amount <= balance:
        balance = balance- amount
        print("Withdraw i succesfull")
        print("Reamining balance:",balance)
    else:
        print("Less amount")

else:
    print("Invalid pin")

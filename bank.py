
def main():
    history=[]
    initial_balance=10000
    balance=initial_balance
    deposit_total=0
    withdraw_total=0
    operations=["1. Deposit money","2. Withdraw money","3. View transaction history","4. View current balance","5. Exit"]
    print("*****     SERVICES     *****\n")
    for op in operations:
        print(op)

    while True:

        try:
            operation=int(input("\nSERVICE CODE: "))
            if operation not in [1,2,3,4,5]:
                raise ValueError
        except ValueError:
            print("Invalid Input, Enter appropriate service code.")
            pass
        else:
            if operation==1:
                balance,history,deposit_total=deposit_money(balance,history,deposit_total)
            elif operation==2:
                balance,history,withdraw_total=withdraw_money(balance,history,withdraw_total)
            elif operation==3:
                transaction_history(history)
            elif operation==4:
                balance=money_balance(balance)
            elif operation==5:
                print(f"Inital Balance: {initial_balance}")
                print(f"Total Deposited: {deposit_total}")
                print(f"Total Withdrawn: {withdraw_total}")
                print(f"Current Balance: {balance}\n")
                print("PROGRAM CLOSED")
                break
  

                



def deposit_money(balance,history,deposit_total):
    while True: 
        try: 
            deposit = int(input("Deposit Money: "))
            if deposit<=0:
                raise ValueError
            balance+=deposit
            deposit_total+=deposit
            print(f"Successfully deposited ${deposit}")
            history.append(f"Deposited ${deposit} | Balance: {balance}")
            return balance,history,deposit_total
        except ValueError:
            print("Invalid Input")
            pass


def withdraw_money(balance,history,withdraw_total):
    while True:
        try:
            withdraw=int(input("Withdrawl Money: "))
            if withdraw>balance:
                print("Withdrawl amount greater than balance")
                pass
            elif withdraw<=0:
                raise ValueError
            else:
                print(f"Successfully withdrawn ${withdraw}")
                balance=balance-withdraw
                withdraw_total+=withdraw
                history.append(f"Withdrawn ${withdraw} | Balance: {balance}")
                return balance,history,withdraw_total
                
        except ValueError:
            print("Invalid Input")
            pass


def money_balance(balance):
    print(f"Bank Balance: {balance}")
    return balance

def transaction_history(history):
    if not history:
        print("No Transaction History ")
    else:
        for i in range(len(history)):
            print(f"{i+1}. {history[i]}")
        



if __name__ == "__main__":
    main()

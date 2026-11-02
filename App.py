import utils.session
def showBalance(balance):
    print(f"Your balance is {balance}")

def deposit(balance):
    amount=int(input("Enter the amount to be deposited: "))
    if amount<0:
        print("Enter a valid amount")
    else:
        return amount


def withdraw(balance):
     amount=int(input('Enter amount to withdraw: '))
     if(amount> balance):
            print("Insufficient amount to withdraw")
     elif amount <0:
            print("Amount must be greater than 0")
     else:
         return amount
def main():
        balance=0
        is_running=True

        while is_running:
            print("Banking Program")
            print('1.Show balance')
            print('2.Deposit')
            print('3.Withdraw')
            print('4.Exit')

            choice=input('Select an option: (1-4): ')
            if(choice=='1'):
                showBalance(balance)

            elif(choice=='2'):
                    balance+=deposit(balance)
            elif(choice=='3'):
                    balance-= withdraw(balance)
            elif(choice=='4'):
                        exit
            else: print("That is invalid choice")

        print("Welcome!Have a nice day")

main()
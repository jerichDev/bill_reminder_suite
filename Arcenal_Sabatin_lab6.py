class BankAccount:
    

    def __init__(self, account_number, account_name, initial_balance, pin):
        # >> Private Attributes >>
        self.__account_number = account_number
        self.__account_name = account_name
        self.__balance = initial_balance
        self.__pin = pin
        self.__transactions = [] #history



    # Public Methods (Controlled Access)
    def get_account_number(self):
       return self.__account_number

    def get_account_name(self):
        return self.__account_name

    def get_balance(self):
        return self.__balance


    # Read-only Transaction History :)
    def get_transaction_history(self):
        return tuple(self.__transactions)
    
    # Pin Verification :>
    def __verify_pin(self, pin):
        if pin != self.__pin:
            raise ValueError("Invalid PIN")



    # Transaction Method
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Accepts only positive Amounts or Higher than 0.")
        
        self.__balance += amount
        self.__transactions.append(f"Deposited: {amount}")
        return f"Deposit Successful. New balance: {self.__balance}"


    def withdraw(self, amount, pin):
        if amount <= 0:
            raise ValueError("Accepts only positive Amounts or Higher than 0.")
        
        self.__verify_pin(pin)

        if amount > self.__balance:
            raise ValueError("Insufficient balance.")

        self.__balance -= amount
        self.__transactions.append(f'Withdrew: {amount}')
        return f"Withdrawal successful. New balance: {self.__balance}"

    # Interest Method
    def apply_interest(self, rate):
        if rate < 0:
            raise ValueError("Interest rate cannot be negative.")
         
        interest = self.__balance * rate
        self.__balance += interest
        self.__transactions.append(f"Interest applied: {interest}")
        return f'Interest applied. New balance: {self.__balance}'



acc_1 = BankAccount('12345', 'JEEM6969', 1000, 4321)
# acc_1 transactions.
acc_1.deposit(500) 
print(acc_1.get_balance()) #1500
acc_1.withdraw(700, 4321) 
print(acc_1.get_balance()) #800
#acc_1.withdraw(1000, 4321) 
#print(acc_1.get_balance()) # -200 Error!!

print(acc_1.apply_interest(0.05))

print("Transaction History (acc1):")
print(acc_1.get_transaction_history())




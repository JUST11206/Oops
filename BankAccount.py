#This is a BankSystem

class BankAccount:
    def __init__(self , account_name,balance ,pin):
        self.account_name = account_name
        self.__balance = balance
        self.__pin = pin
    
    def total_balance(self,pin):
        if(pin == self.__pin):
            # print(self.account_name)
            return  self.account_name,self.__balance
        else:
            print("Invalid PIN!")

    
    def deposit(self,amount,pin):
        if pin == self.__pin:
            if(amount > 0):
                self.__balance += amount
                print(f"Deposit Success : {amount}")        
            else:
                print("Insufficent Amount!")
        else:
            print("Invalid PIN")        

        
    
    def widraw(self , amount,pin):
        if(amount <= 0):
            print("Invalid Amount!")
        elif(amount <= self.__balance and pin == self.__pin):
            self.__balance -= amount
            print(f"Widraw Success : {amount}")
        else:
            print("Insufficent balance!")

#creating objects

# print("Welcome to ABC Bank")
# account1 = BankAccount("Ansh",10000,0000)

# print(account1.total_balance(0000))
# account1.deposit(5000,0000)

# print(account1.total_balance(0000))

# account1.widraw(11000,0000)

# print(account1.total_balance(0000))


# account2 = BankAccount("Arushi",10000,1111)
# account2.deposit(10000,1111)
# print(account2.total_balance(1111))
# account2.widraw(20000,1111)
# print(account2.total_balance(1111))

# #Error raised bcz __balance can't not modify or use in external of the class in encapsulation
# ##print(account1.__balance) 
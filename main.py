#diff btw import module and from module import module ?
from product import Product

product3 = Product("Apple",100 , 10)
product3.purchase(1)
product3.display_details()

from BankAccount import BankAccount
name = input("Enter name of Account holder :")

amount = 10000
account3 = BankAccount(name,amount,1234)
account3.deposit(5000,1234)
print(account3.total_balance(1234))
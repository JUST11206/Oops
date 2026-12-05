#This is a opps concept 1 program

class Product:
    def __init__(self , name , price , stock):  #create function
        self.name = name
        self.price = price
        self.stock = stock

    def display_details(self):
        print(self.name)
        print(self.price)
        print(self.stock)
        

    def purchase(self , quantity):
        if quantity <= 0:
            print("Invalid quantity")
        elif quantity <= self.stock:
            self.stock = self.stock - quantity   #update quantity
            print("Order Success")
        else:
            print("Out of Stock")

    def add_stock(self,quantity):
        if(quantity <= 0):
            print("Invalid quantity")
        else:
            self.stock += quantity
            print("Stock updated successfully")

    def update_price(self , price):
        if(price <= 0):
            print("Invalid price")
        else:
            self.price = price
            print("Price updated successfully")

    def total_value(self):
        return self.price * self.stock        

#creating objects

# product1 = Product("Laptop",50000,10)
# product2 = Product("Mobile",20000,10)
# #calling
# product1.display_details()
# product1.purchase(5)

# product1.display_details()

# product2.display_details()        
# product2.purchase(5)
# product2.display_details()

# product1.add_stock(5)
# product1.display_details()

# print(product1.total_value())
# print(product2.total_value())

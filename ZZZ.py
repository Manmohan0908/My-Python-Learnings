class Order:
    def __init__(self,item,price):
        self.item = item
        self.price = price

    def __gt__(self,other):
        return self.price > other.price
    
c1 = Order("lund",67)
c2 = Order("chur",900)
print(c1>c2)
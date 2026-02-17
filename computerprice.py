class computer:
    def __init__(self):
        self.__maxprice = 890

    def sell(self):
        print("The selling price is {}".format(self.__maxprice))
    
    def change(self,price):
        self.__maxprice = price

x = computer()
x.sell()

x.__maxprice = 900
x.sell()

x.change(900)
x.sell()

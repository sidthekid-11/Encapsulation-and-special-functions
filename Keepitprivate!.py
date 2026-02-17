class myclass:

    __privatevar = 54

    def __privatemeth(self):
        print("I am in Private Method")

    def hi(self):
        print("the Privat Variable is",myclass.__privatevar)

    
obj = myclass()
obj.hi()
obj.__privatemeth
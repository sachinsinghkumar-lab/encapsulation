class myClass:
    #private variabke
    __privateVar = 27; #"__" means it is locked and u have to use setters amnd getters to retrievee the value


    #privage method
    def __privMeth(self):
        print("Im inside of myClass")

    
    def hello(self):
        print("Private Variable value:", myClass.__privateVar)

    
wasd = myClass()
print(wasd._myClass__privateVar)
wasd.hello()

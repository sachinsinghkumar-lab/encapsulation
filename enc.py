class Employee:

    def __init__(self,name,age,salary):
        self.name = name
        self.__age = age
        self.__salary = salary

    def get_age(self):
        return self.__age
    def get_salary(self):
        return self.__salary
    def set_age(self, age): #can change but standard convejntion is "Get"
        self.__age = age

    def __show(self):
        print("Name:", self.name)
        print("Age:", self.__age)
        print("Salary:",  self.__salary)

    def get_info(self):
        self.__show()

e1 = Employee("John",30,50000)
e1.set_age(311) #you have to make sire that it is correct with preivous
print("Name", e1.name)
print("Age", e1.get_age())
print("Salary", e1.get_salary())
e1.get_info()
    
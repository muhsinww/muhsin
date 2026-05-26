class employee:
    def getname(self):
        self.name=input("employee name: ")

class salaryemployee(employee):
    def getsalary(self):
        self.basic=int(input("basic salary: "))
        self.bonus=int(input("bonus: "))

    def calculate(self):
        total=self.basic+self.bonus

        print("employee name:",self.name)
        print("total salary:",total)

obj=salaryemployee()
obj.getname()
obj.getsalary()
obj.calculate()
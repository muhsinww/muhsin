from annotationlib import annotations_to_string


class person:
    def getname(self):
        self.name=input("student name:")

class student(person):
    def getmarks(self):
        self.mark1=int(input("mark 1:"))
        self.mark2=int(input("mark 2:"))

    def calculate(self):
        total=self.mark1+self.mark2
        average=total/2

        print("name:",self.name)
        print("total:",total)
        print("average:",average)

obj=student()
obj.getname()
obj.getmarks()
obj.calculate()
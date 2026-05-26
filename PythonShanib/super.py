class College:
    def department(self, dpt_name):
        print("parents method", dpt_name)

class Student(College):
    def department(self, dpt_name):
        super().department("DS")
        print("child method", dpt_name)

obj=Student()
obj.department("CSS")
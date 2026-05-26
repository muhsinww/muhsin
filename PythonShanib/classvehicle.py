class vehicle:
    def start(self):
        print("Vehicle started")

class car(vehicle):
    def drive(self):
        print("Car is driving")

obj=car()
obj.start()
obj.drive()
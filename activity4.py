class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage
    def show(self):
        print("vehicle name:",self.name)
        print("vehicle maximum speed",self.max_speed)
        print("vehicle mileage is",self.mileage)

class bus(vehicle):
    def __init__(self,name,max_speed,mileage,capacity=50):
        super().__init__(name,max_speed,mileage)
        self.capacity=capacity
    def show(self):
        super().show()
        print("vehicle capacity is",self.capacity)
schoolBus=bus("school volvo",180,12)
schoolBus.show()
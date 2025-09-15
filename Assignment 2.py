#Create a program that includes animals or vehicles with the same action (like move()). 
# However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).
class car:
    def move(self):
        print("Driving 🚗")
class plane:
    def move(self):
        print("Flying ✈️")
my_car = car()
my_plane = plane()
my_car.move()
my_plane.move()

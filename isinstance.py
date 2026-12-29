class vehicle:
    pass
class car(vehicle):
    pass
my_car = car()
print(isinstance(my_car,car))
print(isinstance(my_car,vehicle))
print(isinstance(my_car,int))
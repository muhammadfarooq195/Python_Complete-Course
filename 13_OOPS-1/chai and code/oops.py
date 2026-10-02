class Car:

    total_cars = 0

    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model
        Car.total_cars += 1

    def get_brand(self):
        return self.__brand + " ! "

    def full_name(self):
        return f"{self.__brand} {self.__model}"

    def fuel_type(self):
        return "Petrol or Diesel"

    @staticmethod
    def general_description():
        return "Cars are vehicles that run on roads and are used for transportation."

    @property
    def model(self):
        return self.__model

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super(). __init__(brand, model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric Charge"


# my_tesla = ElectricCar("Tesla", "Model S", "85 kWh")

# print(isinstance(my_tesla, Car))
# print(isinstance(my_tesla, ElectricCar))


# print(my_tesla.__brand)
# print(my_tesla.get_brand())
# print(my_tesla.fuel_type())


# safari = Car("Tata", "safari")
# safari.model = "city"
# safari2 =Car("Tata", "Nexon")
# print(safari.fuel_type())
# print(safari2.fuel_type())
# print(Car.total_cars)
# print(Car.general_description())
# print(safari.model)


# my_car = Car("Ford", "Mustang")
# print(my_car.model)
# print(my_car.brand)
# print(my_car.full_name())

# class Battery:
#     def Battery_info(self):
#         return "This is a battery class"

# class Engine:
#     def Engine_info(self):
#         return "This is a engine class"

# class ElectricCartwo(Battery, Engine , Car):
#     pass

# my_new_tesla = ElectricCartwo("Tesla", "Model X")
# print(my_new_tesla.Battery_info())
# print(my_new_tesla.Engine_info())
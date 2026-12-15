
# Parent class
class Vehicle:
    def __init__(self, vehicle_number, rent_per_day):
        self.__vehicle_number = vehicle_number
        self.rent_per_day = rent_per_day

    def get_vehicle_number(self):
        return self.__vehicle_number

    def display_details(self):
        print("Vehicle Number:", self.__vehicle_number)
        print("Rent Per Day: ₹", self.rent_per_day)


# Child class
class Car(Vehicle):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats):
        super().__init__(vehicle_number, rent_per_day)
        self.number_of_seats = number_of_seats

    def display_details(self):
        print("Vehicle Number:", self.get_vehicle_number())
        print("Rent Per Day: ₹", self.rent_per_day)
        print("Number of Seats:", self.number_of_seats)


# Grandchild class
class ElectricCar(Car):
    def __init__(self, vehicle_number, rent_per_day,
                 number_of_seats, battery_capacity):
        super().__init__(vehicle_number, rent_per_day, number_of_seats)
        self.battery_capacity = battery_capacity

    def display_details(self):
        print("Vehicle Number:", self.get_vehicle_number())
        print("Rent Per Day: ₹", self.rent_per_day)
        print("Number of Seats:", self.number_of_seats)
        print("Battery Capacity:", self.battery_capacity, "kWh")


# Creating ElectricCar object
car1 = ElectricCar("TN 36 AB 1234", 2000, 5, 75)

# Rental cost calculation
rental_days = 3
total_cost = car1.rent_per_day * rental_days

# Display details
print("----- Electric Car Details -----")
car1.display_details()

print("Rental Days:", rental_days)
print("Total Rental Cost: ₹", total_cost)

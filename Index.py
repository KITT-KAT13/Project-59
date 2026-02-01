# Parent class
class Vehicle:
    def __init__(self, name, max_passengers):
        self.name = name
        self.max_passengers = max_passengers

    def vehicle_info(self):
        return f"Vehicle: {self.name}, Max passengers: {self.max_passengers}"


# Child class
class Bus(Vehicle):
    def __init__(self, name, max_passengers, fare_per_person):
        super().__init__(name, max_passengers)  # Inherit attributes from Vehicle
        self.fare_per_person = fare_per_person

    def calculate_total_fare(self):
        total_fare = self.max_passengers * self.fare_per_person
        return f"Total fare for {self.max_passengers} passengers: £{total_fare}"


# Example usage
bus1 = Bus("School Bus", 100, 2.5)
print(bus1.vehicle_info())
print(bus1.calculate_total_fare())

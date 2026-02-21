class VehicleUnavailableException(Exception):
    pass

class InvalidDaysException(Exception):
    pass



class Vehicle:
    def __init__(self, id, model, rent_per_day, available=True):
        self.id = id
        self.model = model
        self.rent_per_day = rent_per_day
        self.available = available

    def vehicle_type(self):
        return "Generic Vehicle"

    def __str__(self):
        status = "Available" if self.available else "Not Available"
        return f"{self.vehicle_type()} | ID: {self.id} | Model: {self.model} | Rent/Day: {self.rent_per_day} | {status}"


class Car(Vehicle):
    def vehicle_type(self):
        return "Car"


class Bike(Vehicle):
    def vehicle_type(self):
        return "Bike"



class AvailableVehicleIterator:
    def __init__(self, vehicles):
        self.vehicles = vehicles
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.vehicles):
            v = self.vehicles[self.index]
            self.index += 1
            if v.available:
                return v
        raise StopIteration



class RentalService:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def display_all(self):
        for v in self.vehicles:
            print(v)

    def display_available(self):
        print("---- Available Vehicles ----")
        for v in AvailableVehicleIterator(self.vehicles):
            print(v)

    def rent_vehicle(self, vehicle_id, days):
        if days <= 0:
            raise InvalidDaysException("Days must be greater than 0.")

        for v in self.vehicles:
            if v.id == vehicle_id:
                if not v.available:
                    raise VehicleUnavailableException(f"Vehicle ID {vehicle_id} is not available for rent.")

                v.available = False
                amount = v.rent_per_day * days
                print(f"Vehicle {v.model} rented successfully for {days} days. Bill = ₹{amount}")
                return amount

        print("Vehicle not found.")

    def return_vehicle(self, vehicle_id):
        for v in self.vehicles:
            if v.id == vehicle_id:
                v.available = True
                print(f"Vehicle ID {vehicle_id} returned successfully!")
                return
        print("Vehicle not found.")


if __name__ == "__main__":
    service = RentalService()

    # Adding vehicles (composition)
    service.add_vehicle(Car(1, "Honda City", 1200))
    service.add_vehicle(Car(2, "Hyundai Creta", 1500))
    service.add_vehicle(Bike(3, "Royal Enfield", 500))
    service.add_vehicle(Bike(4, "Activa 6G", 300))

    while True:
        print("\n----- Vehicle Rental System -----")
        print("1. Show All Vehicles")
        print("2. Show Available Vehicles")
        print("3. Rent a Vehicle")
        print("4. Return a Vehicle")
        print("5. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                service.display_all()

            elif choice == "2":
                service.display_available()

            elif choice == "3":
                vid = int(input("Enter Vehicle ID to rent: "))
                days = int(input("Enter number of days: "))
                service.rent_vehicle(vid, days)

            elif choice == "4":
                vid = int(input("Enter Vehicle ID to return: "))
                service.return_vehicle(vid)

            elif choice == "5":
                print("Exiting...")
                break

            else:
                print("Invalid choice!")

        except (VehicleUnavailableException, InvalidDaysException) as e:
            print("Error:", e)

        except ValueError:
            print("Invalid input! Please enter numbers only.")

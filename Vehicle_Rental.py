
class VehicleUnavailableError(Exception):
    """Raised when a vehicle is already rented"""
    pass

class InvalidDaysError(Exception):
    """Raised when entered rental days are invalid"""
    pass



class Vehicle:
    def __init__(self, vid, model, rent_per_day, available=True):
        self.vid = vid
        self.model = model
        self.rent_per_day = rent_per_day
        self.available = available

    def vehicle_type(self):
        return "Generic Vehicle"

    def __str__(self):
        status = "Available" if self.available else "Rented"
        return f"ID: {self.vid}, Model: {self.model}, Type: {self.vehicle_type()}, Rent/Day: ₹{self.rent_per_day}, Status: {status}"



class Car(Vehicle):
    def vehicle_type(self):
        return "Car"

class Bike(Vehicle):
    def vehicle_type(self):
        return "Bike"


class RentalService:
    def __init__(self):
        self.vehicles = []  


    def __iter__(self):
        for vehicle in self.vehicles:
            if vehicle.available:
                yield vehicle


    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def display_all(self):
        print("\n--- All Vehicles ---")
        for v in self.vehicles:
            print(v)

    def display_available(self):
        print("\n--- Available Vehicles ---")
        for v in self:
            print(v)


    def rent_vehicle(self, vid, days):
        if days <= 0:
            raise InvalidDaysError("Days must be greater than 0.")

        for v in self.vehicles:
            if v.vid == vid:
                if not v.available:
                    raise VehicleUnavailableError(f"Vehicle {v.model} is already rented.")
                v.available = False
                bill = v.rent_per_day * days
                print(f"{v.model} rented successfully for {days} days. Total Bill: ₹{bill}")
                return
        print("Vehicle ID not found.")

    # Return a vehicle
    def return_vehicle(self, vid):
        for v in self.vehicles:
            if v.vid == vid:
                if v.available:
                    print(f"Vehicle {v.model} is not rented currently.")
                else:
                    v.available = True
                    print(f"Vehicle {v.model} returned successfully.")
                return
        print("Vehicle ID not found.")



if __name__ == "__main__":
    service = RentalService()


    service.add_vehicle(Car(1, "Swift", 1200))
    service.add_vehicle(Car(2, "Hyundai i20", 1500))
    service.add_vehicle(Bike(3, "Honda Shine", 500))
    service.add_vehicle(Bike(4, "Royal Enfield", 800))

    while True:
        print("\n========== VEHICLE RENTAL SYSTEM ==========")
        print("1. Display All Vehicles")
        print("2. Display Available Vehicles")
        print("3. Rent a Vehicle")
        print("4. Return a Vehicle")
        print("5. Exit")
        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                service.display_all()
            elif choice == "2":
                service.display_available()
            elif choice == "3":
                vid = int(input("Enter Vehicle ID to Rent: "))
                days = int(input("Enter number of days: "))
                service.rent_vehicle(vid, days)
            elif choice == "4":
                vid = int(input("Enter Vehicle ID to Return: "))
                service.return_vehicle(vid)
            elif choice == "5":
                print("Thank you for using Vehicle Rental System. 🚘")
                break
            else:
                print("Invalid choice. Try again.")
        except (VehicleUnavailableError, InvalidDaysError) as e:
            print("Error:", e)
        except ValueError:
            print("Please enter valid numeric values.")

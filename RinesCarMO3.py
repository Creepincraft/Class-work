class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type


class Automobile(Vehicle):
    def __init__(self, year, make, model, doors, roof):
        super().__init__(vehicle_type="car")
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof


def get_user_input():

    year = input("Enter the year of the car: ")
    make = input("Enter the make of the car: ")
    model = input("Enter the model of the car: ")
    doors = input("Enter the number of doors (2 or 4): ")
    roof = input("Enter the type of roof (solid or sun roof): ")

    if doors not in ['2', '4']:
        print("Invalid number of doors. Defaulting to 4.")
        doors = '4'
    
    if roof not in ['solid', 'sun roof']:
        print("Invalid roof type. Defaulting to solid.")
        roof = 'solid'
    
    return year, make, model, doors, roof


def main():
    print("Welcome to the car info app!")

    year, make, model, doors, roof = get_user_input()

    car = Automobile(year, make, model, doors, roof)

    print("\nVehicle Information:")
    print(f"Vehicle type: {car.vehicle_type}")
    print(f"Year: {car.year}")
    print(f"Make: {car.make}")
    print(f"Model: {car.model}")
    print(f"Number of doors: {car.doors}")
    print(f"Type of roof: {car.roof}")


if __name__ == "__main__":
    main()

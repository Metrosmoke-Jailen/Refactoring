# Move Field

class Car:
    """Represents a car and its major components."""

    def __init__(self, engine, wheels, cabin, fuel_tank):
        self.engine = engine
        self.wheels = wheels
        self.cabin = cabin
        self.fuel_tank = fuel_tank

        for wheel in self.wheels:
            wheel.set_car(self)

class Wheel:
    """Represents a wheel with its own tire pressure sensor."""

    def __init__(self, tpms, wheel_location=None, car=None):
        self.tpms = tpms
        self.wheel_location = wheel_location
        self.car = car

    def install_tire(self):
        """Simulate installing a new tire."""
        print("Removing old tube.")
        print(
            "Cleaned TPMS:",
            self.tpms.get_serial_number(),
        )
        print("Installed new tube.")

    def read_tire_pressure(self):
        """Return the pressure reported by this wheel's TPMS."""
        return self.tpms.get_pressure()

    def set_car(self, car):
        """Associate this wheel with a car."""
        self.car = car

class Tpms:
    """Tire Pressure Monitoring System."""

    SENSOR_TRANSMIT_RANGE = 300  # feet
    SENSOR_PRESSURE_RANGE = (8, 300)  # PSI
    BATTERY_LIFE = 6  # years

    def __init__(self, serial_number):
        self.serial_number = serial_number

    def get_pressure(self):
        return 3

    def get_serial_number(self):
        return self.serial_number

class Engine:
    """Represents the car's engine."""

class FuelTank:
    """Represents the car's fuel tank."""

class Cabin:
    """Represents the car's passenger cabin."""

if __name__ == "__main__":
    engine = Engine()

    wheels = [
        Wheel(Tpms(983408543), "front-right"),
        Wheel(Tpms(4343083), "front-left"),
        Wheel(Tpms(23654835), "back-right"),
        Wheel(Tpms(3498857), "back-left"),
    ]

    cabin = Cabin()
    fuel_tank = FuelTank()

    my_car = Car(engine, wheels, cabin, fuel_tank)

    for wheel in my_car.wheels:
        print(
            wheel.wheel_location,
            "pressure:",
            wheel.read_tire_pressure(),
        )

    my_car.wheels[0].install_tire()
# by Kami Bigdely
# Docstrings and blank lines
class OnBoardTemperatureSensor:
    """Represents an onboard temperature sensor."""

    VOLTAGE_TO_TEMP_FACTOR = 5.6

    def __init__(self):
        """Initialize the temperature sensor."""
        pass

    def read_voltage(self):
        """Return the current sensor voltage."""
        return 2.7

    def get_temperature(self):
        """Calculate and return the temperature in Celsius."""
        return (
            self.read_voltage()
            * OnBoardTemperatureSensor.VOLTAGE_TO_TEMP_FACTOR
        )

class CarbonMonoxideSensor:
    """Represents a carbon monoxide sensor."""
   
    VOLTAGE_TO_CO_FACTOR = 0.048
    
    def __init__(self, temperature_sensor):
        """Initialize the carbon monoxide sensor."""
        
        self.on_board_temp_sensor = temperature_sensor
        
        if not self.on_board_temp_sensor:
            self.on_board_temp_sensor = OnBoardTemperatureSensor()
    
    def get_carbon_monoxide_level(self):
        """Calculate and return the carbon monoxide level."""
        
        sensor_voltage = self.read_sensor_voltage()
        
        self.carbon_monoxide = (
            CarbonMonoxideSensor.convert_voltage_to_carbon_monoxide_level(
                sensor_voltage,
                self.on_board_temp_sensor.get_temperature(),
            )
        )

        return self.carbon_monoxide
    def read_sensor_voltage(self):
        """Read and return the sensor voltage."""
        # In real life, it should read from hardware.
        return 2.3

    @staticmethod
    def convert_voltage_to_carbon_monoxide_level(
        voltage,
        temperature,
    ):
        """Convert sensor voltage and temperature into a CO level."""

        return (
            voltage
            * CarbonMonoxideSensor.VOLTAGE_TO_CO_FACTOR
            * temperature
        )
    
class DisplayUnit:
    """Represents a display unit for sensor readings."""

    def __init__(self):
        """Initialize the display unit."""
        self.string = ""

    def display(self, msg):
        """Print a message to the display."""
        print(msg)

class CarbonMonoxideDevice():
    """Combines a carbon monoxide sensor and a display unit."""

    def __init__(self, co_sensor, display_unit):
        """Initialize the device with its sensor and display."""

        self.carbon_monoxide_sensor = co_sensor
        self.display_unit = display_unit

    def display(self):
        """Display the current carbon monoxide level."""

        msg = (
            "Carbon Monoxide Level is: "
            + str(
                self.carbon_monoxide_sensor.get_carbon_monoxide_level()
            )
        )

        self.display_unit.display(msg)

if __name__ == "__main__":
    temp_sensor = OnBoardTemperatureSensor()
    co_sensor = CarbonMonoxideSensor(temp_sensor)
    display_unit = DisplayUnit()
    
    co_device = CarbonMonoxideDevice(co_sensor, display_unit)
    co_device.display()

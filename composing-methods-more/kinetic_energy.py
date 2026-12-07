# By Kami Bigdely
# Remove assignment to method parameter.

"""Calculate kinetic energy using converted measurement units."""

class Distance:
    """Represent a distance and its measurement unit."""

    def __init__(self, value, unit):
        self.value = value
        self.unit = unit

class Mass:
    """Represent a mass and its measurement unit."""

    def __init__(self, value, unit):
        self.value = value
        self.unit = unit

def calculate_kinetic_energy(mass, distance, time):
    """Calculate kinetic energy after converting units."""

    # Convert distance to kilometers.
    if distance.unit == "km":
        distance_in_km = distance
    elif distance.unit == "ly":
        distance_in_km = Distance(
            distance.value * 9.461e12,
            "km"
        )
    else:
        print("Distance unit is unknown.")
        return None

    # Calculate speed in kilometers per second.
    speed = distance_in_km.value / time

    # Convert mass to kilograms.
    if mass.unit == "kg":
        mass_in_kg = mass
    elif mass.unit == "solar-mass":
        mass_in_kg = Mass(
            mass.value * 1.98892e30,
            "kg"
        )
    else:
        print("Mass unit is unknown.")
        return None

    # Calculate kinetic energy.
    kinetic_energy = 0.5 * mass_in_kg.value * speed ** 2

    return kinetic_energy

def main():
    """Run the kinetic energy calculation."""

    mass = Mass(2, "solar-mass")
    distance = Distance(2, "ly")
    time = 3600e20

    result = calculate_kinetic_energy(mass, distance, time)

    print(result)

if __name__ == "__main__":
    main()

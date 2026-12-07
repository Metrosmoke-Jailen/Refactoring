
# Replace Magic Numbers with Symbolic Constants

COULOMB_CONSTANT = 8.9875517923e9
DISTANCE_POWER = 2

EVEN_NUMBER_DIVISOR = 2
EVEN_NUMBER_REMAINDER = 0

def calculate_electric_force(charge_1, charge_2, distance):
    """Calculate the electric force between two point charges."""
    if distance == 0:
        raise ValueError("Distance cannot be zero.")

    return (
        COULOMB_CONSTANT
        * charge_1
        * charge_2
        / (distance ** DISTANCE_POWER)
    )

def is_even(number):
    """Return True if a number is even."""
    return (
        number % EVEN_NUMBER_DIVISOR
        == EVEN_NUMBER_REMAINDER
    )

def main():
    """Run the electric force and even-or-odd programs."""
    charge_1 = float(input("Enter a value of charge q1: "))
    charge_2 = float(input("Enter a value of charge q2: "))
    distance = float(
        input("Enter the distance between two charges: ")
    )

    force = calculate_electric_force(
        charge_1,
        charge_2,
        distance,
    )

    print(
        "Electric Force between q1 and q2 is:",
        force,
        "Newton",
    )

    number = int(input("Enter an integer number: "))

    if is_even(number):
        print(number, "is an even number.")
    else:
        print(number, "is an odd number.")

if __name__ == "__main__":
    main()

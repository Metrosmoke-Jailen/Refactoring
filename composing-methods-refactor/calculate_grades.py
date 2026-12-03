
"""Calculate and display grade statistics."""

import math


def get_grades():
    """Collect five grades from the user."""
    grades = []

    for _ in range(5):
        grades.append(int(input("Enter a grade: ")))

    return grades


def calculate_mean(grades):
    """Calculate the arithmetic mean of the grades."""
    return sum(grades) / len(grades)


def calculate_standard_deviation(grades, mean):
    """Calculate the population standard deviation."""
    squared_differences = sum(
        (grade - mean) ** 2 for grade in grades
    )

    return math.sqrt(squared_differences / len(grades))


def print_statistics(mean, standard_deviation):
    """Display the calculated grade statistics."""
    print("****** Grade Statistics ******")
    print("The grades' mean is:", mean)
    print(
        "The population standard deviation of grades is:",
        round(standard_deviation, 3)
    )
    print("****** END ******")


def main():
    """Run the grade statistics program."""
    grades = get_grades()
    mean = calculate_mean(grades)
    standard_deviation = calculate_standard_deviation(
        grades, mean
    )

    print_statistics(mean, standard_deviation)


if __name__ == "__main__":
    main()

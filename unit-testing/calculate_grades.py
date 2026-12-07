import math


def display_grade_stat():
    """Gathers grade statistics and prints them."""

    grade_list = read_input()

    mean, standard_deviation = calculate_stat(grade_list)

    print_stat(mean, standard_deviation)


def read_input():
    """Gets five grades from the user."""

    grade_list = []
    n_student = 5

    for _ in range(n_student):
        grade_list.append(int(input("Enter a number: ")))

    return grade_list


def calculate_stat(grade_list):
    """
    Calculates the mean and population standard deviation
    of a list of grades.
    """

    if not grade_list:
        raise ValueError("Grade list cannot be empty.")

    mean = sum(grade_list) / len(grade_list)

    sum_of_sqrs = 0

    for grade in grade_list:
        sum_of_sqrs += (grade - mean) ** 2

    standard_deviation = math.sqrt(
        sum_of_sqrs / len(grade_list)
    )

    return mean, standard_deviation


def print_stat(mean, sd):
    """Prints the mean and standard deviation."""

    print("****** Grade Statistics ******")
    print("The grades's mean is:", mean)
    print("The population standard deviation of grades is:", round(sd, 3))
    print("****** END ******")


if __name__ == "__main__":
    display_grade_stat()
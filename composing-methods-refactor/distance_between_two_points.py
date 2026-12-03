
"""Calculate distances between two points."""

import math


def calculate_distance(x1, y1, x2, y2):
    """Calculate the Euclidean distance between two points."""
    x_difference = x1 - x2
    y_difference = y1 - y2

    return math.sqrt(
        x_difference ** 2 + y_difference ** 2
    )


def main():
    """Calculate and display two distances."""

    # Distance between two circle centers.
    x1, y1 = 4, 4.25
    x2, y2 = 53, -5.35

    distance = calculate_distance(x1, y1, x2, y2)
    print("Distance:", distance)

    # Length of vector AB.
    xa, ya = -36, 97
    xb, yb = 0.34, 0.91

    length = calculate_distance(xa, ya, xb, yb)
    print("Length:", length)


if __name__ == "__main__":
    main()

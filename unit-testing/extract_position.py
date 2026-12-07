
import re


def extract_position(line):
    """
    Extracts a numeric x-coordinate from a message.

    Returns the coordinate as a string.
    Returns None if the message is empty, contains
    debug/error information, or has no valid coordinate.
    """

    if not isinstance(line, str) or not line:
        return None

    lowered_line = line.lower()

    if "debug" in lowered_line or "error" in lowered_line:
        return None

    position_pattern = r"x:\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)"

    match = re.search(position_pattern, line)

    if match:
        return match.group(1)

    return None


if __name__ == "__main__":
    result1 = extract_position(
        "|error| numerical calculations could not converge."
    )
    print(result1)

    result2 = extract_position(
        "|update| the positron location in the particle accelerator is x:21.432"
    )
    print(result2)

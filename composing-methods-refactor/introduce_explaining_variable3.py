
"""Determine whether cooking criteria are satisfied."""

WELL_DONE = 900000
MEDIUM = 600000
COOKED_CONSTANT = 0.05


def is_cooking_criteria_satisfied(
    time, temperature, pressure, desired_state
):
    """Check whether the cooking requirements are satisfied."""

    cooking_value = (
        time * temperature * pressure * COOKED_CONSTANT
    )

    if desired_state == "well-done":
        required_value = WELL_DONE
    elif desired_state == "medium":
        required_value = MEDIUM
    else:
        return False

    return cooking_value >= required_value
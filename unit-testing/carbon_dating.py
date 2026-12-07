import math

T_HALF = 5730
DECAY_CONSTANT = -0.693

# TODO: Write a unit test which feed 0.35 to the function.
# The result should be '8680.34'.
    # - Does the function handle every possible input correctly?
    # - What if the input is zero or negative?
    # - Add the necessary logic to make sure the function handle every possible input properly. Then write a unit test against this special case.

def get_age_carbon_14_dating(carbon_14_ratio):
    """
    Returns the estimated age of a sample in years.

    carbon_14_ratio:
        The remaining proportion of Carbon-14 compared
        to the amount found in living tissue.

        Valid range: 0 < ratio <= 1
    """

    if not isinstance(carbon_14_ratio, (int, float)) or isinstance(carbon_14_ratio, bool):
        raise TypeError("Carbon-14 ratio must be a number.")

    if not math.isfinite(carbon_14_ratio):
        raise ValueError("Carbon-14 ratio must be finite.")

    if carbon_14_ratio <= 0 or carbon_14_ratio > 1:
        raise ValueError("Carbon-14 ratio must be greater than 0 and no greater than 1.")

    return math.log(carbon_14_ratio) / DECAY_CONSTANT * T_HALF

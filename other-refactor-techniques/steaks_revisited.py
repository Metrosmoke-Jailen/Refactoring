# Extract Class

class Steak:
    """Represents a steak and its cooking progress."""

    COOKED_CONSTANT = 0.05

    WELL_DONE_THRESHOLD = 3000
    MEDIUM_THRESHOLD = 2500

    WELL_DONE = "well-done"
    MEDIUM = "medium"

    def __init__(self, cooking_time, temperature, pressure):
        self.cooking_time = cooking_time
        self.temperature = temperature
        self.pressure = pressure

    def get_cooking_progress(self):
        """Calculate the steak's cooking progress."""
        return (
            self.cooking_time
            * self.temperature
            * self.pressure
            * self.COOKED_CONSTANT
        )

    def is_well_done(self):
        """Check whether the steak meets the well-done threshold."""
        return (
            self.get_cooking_progress()
            >= self.WELL_DONE_THRESHOLD
        )

    def is_medium(self):
        """Check whether the steak meets the medium threshold."""
        return (
            self.get_cooking_progress()
            >= self.MEDIUM_THRESHOLD
        )

    def is_cooking_complete(self, desired_state):
        """Check whether the steak has reached the requested state."""
        if desired_state == self.WELL_DONE:
            return self.is_well_done()

        if desired_state == self.MEDIUM:
            return self.is_medium()

        raise ValueError(
            f"Unsupported cooking state: {desired_state}"
        )

if __name__ == "__main__":
    steak = Steak(
        cooking_time=30,  # minutes
        temperature=103,  # Celsius
        pressure=20,  # PSI
    )

    desired_state = Steak.WELL_DONE

    if steak.is_cooking_complete(desired_state):
        print("Cooking is done.")
    else:
        print("Ongoing cooking.")

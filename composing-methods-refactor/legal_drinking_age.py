
"""Check whether a person is allowed to enter a nightclub."""

LEGAL_DRINKING_AGE = 18


class Person:
    """Represent a person with an age."""

    def __init__(self, age):
        self.age = age


def enter_night_club(person):
    """Check the person's age and determine entry eligibility."""
    if person.age > LEGAL_DRINKING_AGE:
        print("Allowed to enter.")
    else:
        print("Entrance of minors is denied.")


def main():
    """Run the nightclub entry check."""
    person = Person(17.9)
    enter_night_club(person)


if __name__ == "__main__":
    main()
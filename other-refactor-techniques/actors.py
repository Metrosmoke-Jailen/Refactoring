# Extract Class

class Actor:
    """Stores information about an actor."""

    HIRING_AGE_YEAR = 1985

    def __init__(self, first_name, last_name, birth_year, movies, email):
        self.first_name = first_name
        self.last_name = last_name
        self.birth_year = birth_year
        self.movies = movies
        self.email = email

    def display_information(self):
        """Display the actor's name and filmography."""
        print(self.first_name, self.last_name)
        print("Movies Played:", end=" ")

        for movie in self.movies:
            print(movie, end=", ")

        print()

    def is_eligible_for_hiring(self):
        """Check whether the actor meets the hiring age criteria."""
        return self.birth_year > self.HIRING_AGE_YEAR

    def send_hiring_email(self):
        """Send a hiring email to the actor."""
        print("Email sent to:", self.email)

actors = [
    Actor(
        first_name="Elizabeth",
        last_name="Debicki",
        birth_year=1990,
        movies=[
            "Tenet",
            "Vita & Virginia",
            "Guardians of the Galaxy",
            "The Great Gatsby",
        ],
        email="deb@makeschool.com",
    ),
    Actor(
        first_name="Jim",
        last_name="Carrey",
        birth_year=1962,
        movies=[
            "Ace Ventura",
            "The Mask",
            "Dumb and Dumber",
            "The Truman Show",
            "Yes Man",
        ],
        email="jim@makeschool.com",
    ),
]

if __name__ == "__main__":
    for actor in actors:
        if actor.is_eligible_for_hiring():
            actor.display_information()
            actor.send_hiring_email()

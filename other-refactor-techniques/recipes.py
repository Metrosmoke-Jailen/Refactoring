# Extract Class
from dataclasses import dataclass

@dataclass
class Recipe:
    """Stores and displays information about a recipe."""

    name: str
    preparation_time: int
    is_vegetarian: bool
    food_type: str
    cuisine: str
    ingredients: list
    instructions: str

    def display(self):
        """Print the recipe's information."""
        vegetarian = "Yes" if self.is_vegetarian else "No"

        print("Name:", self.name)
        print("Prep time:", self.preparation_time, "mins")
        print("Is Veggie?", vegetarian)
        print("Food Type:", self.food_type)
        print("Cuisine:", self.cuisine)
        print("Ingredients:", ", ".join(self.ingredients))
        print("Recipe:", self.instructions)
        print("***")

recipes = [
    Recipe(
        name="Butternut Squash Soup",
        preparation_time=45,
        is_vegetarian=True,
        food_type="soup",
        cuisine="North African",
        ingredients=[
            "butternut squash",
            "onion",
            "carrot",
            "garlic",
            "butter",
            "black pepper",
            "cinnamon",
            "coconut milk",
        ],
        instructions=(
            "Grill the squash, onion, carrot, and garlic until soft "
            "and golden. Blend them with butter and coconut milk. "
            "Transfer the mixture to a pot, add coconut milk, and "
            "simmer for 5 minutes."
        ),
    ),
    Recipe(
        name="Shirazi Salad",
        preparation_time=5,
        is_vegetarian=True,
        food_type="salad",
        cuisine="Iranian",
        ingredients=[
            "cucumber",
            "tomato",
            "onion",
            "lemon juice",
        ],
        instructions=(
            "Dice the cucumbers, tomatoes, and onions. Put them "
            "into a bowl, add lemon juice and salt, and mix thoroughly."
        ),
    ),
    Recipe(
        name="Home-made Beef Sausage",
        preparation_time=60,
        is_vegetarian=False,
        food_type="deli",
        cuisine="All",
        ingredients=[
            "sausage casing",
            "regular ground beef",
            "garlic",
            "coriander seeds",
            "black pepper seeds",
            "fennel seed",
            "paprika",
        ],
        instructions=(
            "Blend coriander seeds, black pepper seeds, fennel seeds, "
            "and garlic to make the seasoning. Mix the seasoning with "
            "ground beef. Put the mixture into a sausage stuffer, "
            "fit the casing over the funnel, and fill the casing."
        ),
    ),
]

if __name__ == "__main__":
    for recipe in recipes:
        recipe.display()

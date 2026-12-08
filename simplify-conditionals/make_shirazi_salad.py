# by Kami Bigdely
# Consolidate conditional expressions

def dice(ingredients):
    print("Diced all ingredients.")

def mix_all(diced_ingredients):
    print("Mixed all.")

def add_salt():
    print("Added salt.")

def pour(liquid):
    print("Poured", liquid + ".")

def make_shirazi_salad(ingredients):
    required_ingredients = {
        "cucumber",
        "tomato",
        "onion",
        "lemon juice",
    }

    if not required_ingredients.issubset(ingredients):
        print("Lacks ingredients.")
        return

    dice(ingredients)
    mix_all(ingredients)
    add_salt()
    pour("lemon juice")

    print("Your yummy Shirazi salad is ready!")

if __name__ == "__main__":
    make_shirazi_salad(
        ["cucumber", "tomato", "lemon juice", "onion"]
    )

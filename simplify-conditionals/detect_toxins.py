# By Kami Bigdely
# Decompose conditional: You have a complicated conditional(if-then-else) statement. Extract
# methods from the condition, then part, and else part(s).

def make_alert_sound():
    print("Made alert sound.")

def make_accept_sound():
    print("Made acceptance sound.")

def contains_toxin(ingredients):
    """Return True if any ingredient is a known toxin."""

    toxins = {
        "sodium nitrate",
        "sodium benzoate",
        "sodium oxide",
    }

    return any(ingredient in toxins for ingredient in ingredients)

def display_toxin_alert():
    """Display a warning and play the alert sound."""

    print("!!!")
    print("There is a toxin in the food!")
    print("!!!")
    make_alert_sound()

def display_toxin_free_message():
    """Display the toxin-free message and play the acceptance sound."""

    print("***")
    print("Toxin Free")
    print("***")
    make_accept_sound()

def inspect_food(ingredients):
    """Inspect ingredients and display the appropriate result."""

    if contains_toxin(ingredients):
        display_toxin_alert()
    else:
        display_toxin_free_message()

if __name__ == "__main__":
    ingredients = ["sodium benzoate"]
    inspect_food(ingredients)

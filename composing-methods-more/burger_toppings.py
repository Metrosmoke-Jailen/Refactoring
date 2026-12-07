
"""Calculate the weights of two different burgers."""

# Common ingredients (grams).
patty = 70
pickle = 20
tomatoes = 25
lettuce = 15
buns = 95

# NY Burger ingredients.
ny_burger_weight = (
    2 * patty
    + 4 * pickle
    + 3 * tomatoes
    + 2 * lettuce
    + 2 * buns
)

print("NY Burger Weight:", ny_burger_weight)

# Seoul Kimchi Burger ingredients.
kimchi = 30
mayo = 5
golden_fried_onion = 20

seoul_kimchi_burger_weight = (
    2 * patty
    + 4 * pickle
    + 3 * tomatoes
    + kimchi
    + mayo
    + golden_fried_onion
    + 2 * buns
)

print("Seoul Kimchi Burger Weight:", seoul_kimchi_burger_weight)

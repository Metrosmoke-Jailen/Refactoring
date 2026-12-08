# by Kami Bigdely
# Consolidate duplicate conditional fragments

def add(mix, something):
    mix.append(something)
    return mix

def mixer_ice_with_cream():
    print("Mixed ice with cream.")
    return ["ice", "cream"]

def make_drink(drink, addons):
    if "strawberry milkshake" in drink:
        mix = mixer_ice_with_cream()
        mix = add(mix, "strawberry")
    elif "coffee" in drink:
        mix = add([], "coffee")
    else:
        return []

    mix = add(mix, addons)

    return mix

if __name__ == "__main__":
    final_drink = make_drink(
        "strawberry milkshake",
        ["milk", "sugar"],
    )
    print(final_drink)

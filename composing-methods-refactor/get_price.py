
"""Calculate an item's final price after a discount."""


def get_base_price(quantity, item_price):
    """Calculate the price before applying a discount."""
    return quantity * item_price


def get_discount_factor(quantity, item_price):
    """Determine the discount based on the base price."""
    if get_base_price(quantity, item_price) > 1000:
        return 0.95

    return 0.98


def get_price(quantity, item_price):
    """Calculate the final discounted price."""
    return (
        get_base_price(quantity, item_price)
        * get_discount_factor(quantity, item_price)
    )


def main():
    """Demonstrate the price calculation."""
    quantity = 20
    item_price = 60

    print("Final price:", get_price(quantity, item_price))


if __name__ == "__main__":
    main()

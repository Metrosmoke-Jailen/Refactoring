# Extract Superclass

class Shape:
    """Base class for drawable geometric shapes."""

    def __init__(self, visible=True):
        self.visible = visible

    def display(self):
        """Display the shape if it is visible."""
        raise NotImplementedError(
            "Subclasses must implement display()."
        )

    def hide(self):
        """Make the shape invisible."""
        self.visible = False

    def make_visible(self):
        """Make the shape visible."""
        self.visible = True

    def set_visible(self, is_visible):
        """Set the shape's visibility."""
        self.visible = is_visible

    def get_center(self):
        """Return the center coordinates of the shape."""
        raise NotImplementedError(
            "Subclasses must implement get_center()."
        )

class Circle(Shape):
    """Represents a circle."""

    def __init__(self, x, y, radius, visible=True):
        super().__init__(visible)
        self.center_x = x
        self.center_y = y
        self.radius = radius

    def display(self):
        """Draw the circle if it is visible."""
        if self.visible:
            print("Drew the circle.")

    def get_center(self):
        """Return the circle's center coordinates."""
        return self.center_x, self.center_y

class Rectangle(Shape):
    """Represents a rectangle."""

    def __init__(self, x, y, width, height, visible=True):
        super().__init__(visible)
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def display(self):
        """Draw the rectangle if it is visible."""
        if self.visible:
            print("Drew the rectangle.")

    def get_center(self):
        """Calculate and return the rectangle's center."""
        center_x = self.x + self.width / 2
        center_y = self.y + self.height / 2

        return center_x, center_y

if __name__ == "__main__":
    circle = Circle(0, 0, 10, False)

    circle.set_visible(True)
    circle.display()

    print("Circle center point:", circle.get_center())

    rectangle = Rectangle(10, 10, 20, 5)

    rectangle.hide()
    rectangle.display()

    rectangle.make_visible()
    rectangle.display()

    print("Rectangle center point:", rectangle.get_center())
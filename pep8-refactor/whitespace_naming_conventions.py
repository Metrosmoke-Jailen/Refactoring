# By Kami Bigdely
# PEP8 - whitespaces and variable names.
class Pizza:
    def __init__ (
        self, 
        mybread_type,
        CHEESE_TYPE,
        meatType,
        pizza_toppings,
        size
    ):
        self.bread_type= mybread_type
        self.cheese_type = CHEESE_TYPE
        self.meatType= meatType
        self.toppings = pizza_toppings
        self.size = size

    @classmethod
    def create_chicago_pizza(cls, size):
        bread = 'deep-dish bread'
        cheese = 'mozzarella cheese'
        meat_type = 'Italian sausage'

        toppings = [
            'green bell pepper',
            'mushroom',
            'chunky tomato sauce',
            'onion'
        ]

        return cls(bread, cheese, meat_type, toppings, size)

    @classmethod
    def create_california_pizza(cls, meat_type, size):
        bread = 'thin crust'
        cheese = 'feta cheese'
        
        toppings = [
            'garlic',
            'spinach',
            'broccoli',
            'olives',
            'red onion',
            'red bell pepper'
        ]
        return cls(bread, cheese, meat_type, toppings, size)

    def print_info(self):
        print('Bread type is: ', self.bread_type)
        print('Cheese type is: ', self.cheese_type)
        print('Meat type is: ', self.meat_type)
        print('Toppings are: ', end='')
        print(', '.join(map(str, self.toppings)))

    def __str__(self):
        return f"Pizza with {self.bread_type}, {self.cheese_type}, {self.meat_type}, {self.toppings}, {self.size}"

my_pizza = Pizza.create_california_pizza('chicken', 'large')
my_pizza.print_info()
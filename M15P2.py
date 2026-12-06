# Christopher Hernandez  M15P2.py  12/3/26

# Process: Creates a class for cars that includes make, model, and sticker price
class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price
        self.discount_price = .90 * sticker_price

# Process: Creates a function that determines the updated price based on which amenities are chosen
def get_updated_price(self):

# Process: Adds $1000 to the sticker price if "Y" is typed for the wheel option
    if self.sports_wheel == "Y":
        return self.sticker_price + 1000

# Process: Adds $3000 to the sticker price if "Y" is typed for the engine option
    elif self.sports_engine == "Y":
        return self.sticker_price + 3000

# Process: Adds $2000 to the sticker price if "Y" is typed for the interior option
    elif self.sports_interior == "Y":
        return self.sticker_price + 2000

# Process: Creates a subclass for sportscars from the cars class but also includes updated price, wheel, engine, and interior options
class Sportscar(Car):
    def __init__(self, make, model, sticker_price, wheel, engine, interior):
        self.sports_wheel = wheel
        self.sports_engine = engine
        self.sports_interior = interior
        self.updated_price = sticker_price

# Process: Sportscar class inherits make, model, and sticker price from cars class
        super().__init__(make, model, sticker_price)

# Process: Instance of car one includes make, model, sticker price
car_one = Car('Honda', 'Civic', 44292, )

# Process: Instance of car two includes make, model, sticker price
car_two = Car('Toyota', 'Accord', 39976, )

# Process: Instance of sportscar two includes make, model, sticker price, wheel option, engine option, and interior option
sportscar_one = Sportscar('McLaren', 'Artura', 81783, str(input("Wheels?: ")), str(input("Engine?: ")), str(input("Interior?: ")))

# Process: Instance of sportscar two includes make, model, sticker price, wheel option, engine option, and interior option
sportscar_two = Sportscar('Lotus', 'Emira', 95632, str(input("Wheels?: ")), str(input("Engine?: ")), str(input("Interior?: ")))

# Process: Displays car one's make, model, sticker price, and discount price
print(f"A {car_one.make} {car_one.model} costs ${car_one.sticker_price} and ${car_one.discount_price} with discount")

# Process: Displays car one's make, model, sticker price, and discount price
print(f"A {car_two.make} {car_one.model} costs ${car_two.sticker_price} and ${car_two.discount_price} with discount")

# Process: Displays sportscar one's make, model, sticker price, and discount price, and updated price
print(f"A {sportscar_one.make} {sportscar_one.model} costs ${sportscar_one.sticker_price}, ${sportscar_one.discount_price} with discount, and ${get_updated_price(sportscar_one)} with extras")

# Process: Displays sportscar one's make, model, sticker price, and discount price, and updated price
print(f"A {sportscar_two.make} {sportscar_one.model} costs ${sportscar_two.sticker_price}, ${sportscar_two.discount_price} with discount, and ${get_updated_price(sportscar_two)} with extras")
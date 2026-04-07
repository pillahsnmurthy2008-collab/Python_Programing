class convert:
    def __init__(self, inches):
        self.inches = inches
    def to_feet(self):
        self.feet = self.inches / 12
    def display(self):
        print("inches: ", self.inches)
        print("feet: ", self.feet)

c = convert(65)
c.to_feet()
c.display()
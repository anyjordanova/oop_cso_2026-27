from types import NotImplementedType
class Rectangle:
    # length = 10
    # width = 5
    # colour = "blue"
    
    def __init__(self, length, width, colour="Blue"):
        self.length = length
        self.width = width
        self.colour = colour

    def display(self):
        print(f"Rectangle[length={self.length}, width={self.width}, colour={self.colour}]")

    def calc_area(self):
        return self.length * self.width

    # Eq 
    def __eq__(self, other) -> bool | NotImplementedType:
        if not isinstance(other, Rectangle):
            return NotImplemented
        
        return (self.length == other.length and
                self.width == other.width and
                self.colour == other.colour)

    # Not equal
    def __ne__(self, other) -> bool | NotImplementedType:
        if not isinstance(other, Rectangle):
            return NotImplemented
        
        return not self == other
        

if __name__ == "__main__":
    rect1 = Rectangle()

    print(f"Length: {rect1.length}")
    print(f"Width: {rect1.width}")
    print(f"Colour: {rect1.colour}")

    rect1.display()
    area = rect1.calc_area()
    print(f"The area of rect1 = {area}")
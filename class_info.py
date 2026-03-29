# Đây là ví dụ cho OOP, với class mẹ Fruits và 2 class con Berry và Citrus 
# Trong ví dụ này sẽ có minh họa của các khái niệm cơ bản của OOP(class, obj, para, prop, method)
# và cac khái niệm khác: kế thừa, polymorphism
class Fruits:
    def __init__(self, name, color, origin = "VietNam"):
        self.name = name
        self.color = color
        self.origin = origin

    def taste(self):
        print(f"This fruit taste like {self.name}")
    
    def __str__(self):
        return f"This fruit is {self.name}, it is {self.color}, from {self.origin}"

# Class con Berry này chỉ kế thừa tên và màu quả, không kế thừa origin    
class Berry(Fruits):
    def __init__(self, name, color, origin = "cold areas"):
        super().__init__(name, color)
        self.origin = origin

    def taste(self):
        print(f"This fruit is sweet and tangy")

# Class con Berry này kế thừa hết các properties  
class Citrus(Fruits):
    def __init__(self, name, color, origin):
        super().__init__(name, color, origin)

    def taste(self):
        print(f"This fruit is sour")

class basket:
    def __init__(self, name = "Minh Thu"):
        self.name = name
        self.inside = [] 
    
    def add_fruit(self, fruit):
        self.inside.append(fruit)
        print(f"Added {fruit} to {self.name}'s basket")

    def remove_fruit(self, fruit):
        self.inside.remove(fruit)
        print(f"Removed {fruit} from {self.name}'s basket")

    def show(self):
        for fruit in self.inside:
            print(fruit)

    def __str__(self):
        return f"This basket belongs to {self.name}"



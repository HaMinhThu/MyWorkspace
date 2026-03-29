# Đây là ví dụ cho encapsulation, inner class
class Fruits:
    def __init__(self, name, color, origin = "VietNam"):
        self.name = name
        self.color = color
        self.__origin = origin
        self.skin = self.Skin()

    def taste(self):
        print(f"This fruit taste like {self.name}")
    
    def check_origin(self):
        print(f"This fruit is from {self.__origin}")

    class Seed:
        def __init__(self, fruit): #Đoạn này cần pass outer class vào vì inner class không nhìn được ra ngoài, nên cần pass lại vào
            self.fruit = fruit

        def grow(self):
            print(f"This seed will become a {self.fruit.name} tree")

    class Skin:
        def __init__(self):
            self.status = "On"

        def peel(self):
            self.status = "Off"
            print("The fruit is peeled")

    def eat(self):
        if self.skin.status == "Off":
            print(f"The {self.name} is ready to eat")
        else:
            print("Peel it first!")

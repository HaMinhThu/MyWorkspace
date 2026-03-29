from class_info import (
    Fruits,
    Berry,
    Citrus,
    basket
)
#Cách import 1
f1 = Fruits("apple", "red")
b1 = Berry("blueberry", "blue", "Canada")
c1 = Citrus("orange", "orange", "China")

#Minh họa về Polymorphism
f1.taste()
b1.taste()
c1.taste()

#Minh họa về method
bk1 = basket()
bk1.add_fruit([f1.name, b1.name, c1.name])
bk1.add_fruit("banana")
bk1.show()

#Dùng __str__ (in obj)
print(bk1)
print(f1)
print(b1)

#cách import 2
import Inner_Encap as example

#Ví dụ gọi function của inner class Seed
f1 = example.Fruits("apple", "color")
s1 = f1.Seed(f1)
s1.grow()
print("\n")

f1.eat()
f1.skin.peel()
f1.eat()
print("\n")

#Ví dụ về encapsulation
#print(f1.__origin)  lỗi vì không được truy cập, phải dùng function
f1.check_origin()
print(f1._Fruits__origin) #Lấy thông tin từ cách Python đặt tên cho property ẩn
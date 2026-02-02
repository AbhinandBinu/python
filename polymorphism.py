class Animal:
    def sound(self):
        print("Animal makes a sound")

class Human:
    def sound(self):
        print("Human says Hello")

def makesound(obj):
    obj.sound()   # Duck typing - only checks behavior, not type

# Objects
a = Animal()
h = Human()

# Calling function
makesound(a)
makesound(h)

#operator overloading example
class Box:

    def __init__(self, value):   

        self.value = value



    def __add__(self, other):    # Correct operator overloading

        return Box(self.value + other.value)



b1 = Box(10)

b2 = Box(20)




b3 = b1 + b2

print(b3.value)


#method overriding example
class Parent:
    def show(self):
        print("Parent's show method")
class Child(Parent):
    def show(self):
        print("Child's overridden show method")
c = Child()
c.show()  # Calls the overridden method in Child class

#method overloading example
class MathOperations:
    def add(self, a, b, c=0):  # Default argument for method overloading
        return a + b + c
math = MathOperations()
print(math.add(5, 10))      # Calls add with 2 arguments
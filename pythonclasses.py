def sqr_two(a,b):
    square = a**2 + b**2
    return square
result = sqr_two(3, 4)
print(result)

def area(l,b):
    result = l*b
    return result
result = area(5, 10)
print(result)

def greater_num(a,b):
    if a>b:
        return a 
    else:
        return b
result = greater_num(10, 20)
print(result)   

def even_odd(number):
    if number % 2 == 0:
        return " even"
    else:
        return " odd"
result = even_odd(7)
print(result)

sum = lambda a,b:a+b
print(sum (5,10))

class Person:
    def __init__ (self,name,age):
        self.name = name
        self.age = age

    def show_details (self):
        print("Name:", self.name)
        print("Age:", self.age)

person1 = Person("Alice", 30)
person1.show_details()

#1
class Car:
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color
    def show(self):
        print("Brand:", self.brand)
        print("Color:", self.color)
car1 = Car("Toyota , honda", "Red , blue")

car1.show()


class Notebook:
    def __init__ (self,title,author):
        self.title = title
        self.author = author
    def display (self):
        print("Title:", self.title)
        print("Author:", self.author)
book1 = Notebook("1984", "George Orwell")
book1.display()

#5
class Employee:
    def __init__ (self,name,salary,department):
        self.name = name
        self.salary = salary
        self.department = department

    def salary_after_increment (self):
        new_salary =  self.salary+self.salary *0.10 
        print("New Salary:", new_salary)

    def info (self):
        print("Name:", self.name)
        print("salary:", self.salary)
        print("Department:", self.department)
employee1 = Employee("John", 50000, "IT")
employee1.info()
employee1.salary_after_increment()
    
   

#2
class Rectangle:
    def __init__ (self,length,breadth):
        self.length = length
        self.breadth = breadth

    def area (self):
            area = self.length * self.breadth
            print("Area:", area)
rectangle1 = Rectangle(5, 10)
rectangle1.area()

#4
class Student:
    def __init__ (self,name,roll_number,marks,grade):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks
        self.grade = grade
    def display_info (self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)
        print("Grade:", self.grade)
student1 = Student("Bob", 101, 95,"A+")
student1.display_info()

#3
class BankAccount:
    def __init__ (self,account_number,account_holder,balance):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def show_details (self):
        print("Account Number:", self.account_number)
        print("Account Holder:", self.account_holder)
        print("Balance:", self.balance)
account1 = BankAccount("123456789", "Alice",1000.0)
account1.show_details()

#6





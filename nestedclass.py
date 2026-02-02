#1
class Student:
    def __init__ (self,name):
        self.name = name
        self.add = self.Student_address("Attingal")
    
    def display_info (self):
        print("Name:", self.name)
        self.add.display_address()

        

    class Student_address():
        def __init__ (self,street):
            self.street = street
            
        def display_address (self):
            print("Street:", self.street)
           
student1 = Student("Bob")
student1.display_info()

#2
class Laptop:
    def __init__ (self,model,brand):
        self.model = model
        self.brand = brand
        self.specs = self.Laptop_spec("16GB","512GB")

    def display_info(self):
        print("Model:", self.model)
        print("Brand:", self.brand)
        self.specs.spec_info

    class Laptop_spec:
        def __init__(self,ram,ssd):
            self.ram = ram
            self.ssd = ssd

        def spec_info(self):
            print("RAM:", self.ram)
            print("SSD:", self.ssd)

laptop1 = Laptop ("HP"," Pavilion")
laptop1.display_info()

#3
class Book:
    def __init__ (self,title,price):
        self.title = title
        self.price = price
        self.author = self.Author("Paulo Coelho","Brazilian")

    def book_info(self):
        print("Title:", self.title)
        print("Price:", self.price)
        self.author.author_info()
        
    class Author:
        def __init__ (self,name,nationality):
            self.name = name
            self.nationality = nationality
        def author_info(self):
            print("Author Name:", self.name)
            print("Nationality:", self.nationality)
book1 = Book("The Alchemist", 300)
book1.book_info()

class University:
    def __init__ (self,name,location):
        self.name = name
        self.location = location
        self.department = self.Department("Computer Science","Dr. Smith")

    def university_info(self):
        print("University Name:", self.name)
        print("Location:", self.location)
        self.department.department_info()

    class Department:
        def __init__ (self,dept_name,head):
            self.dept_name = dept_name
            self.head = head

        def department_info(self):
            print("Department Name:", self.dept_name)
            print("Head of Department:", self.head)
university1 = University("MIT","Cambridge")
university1.university_info()
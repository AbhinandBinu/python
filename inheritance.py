#singleinheritance example
class A:
    def __init__(self):
        self.a=10
        print("the out is",self.a)

class B(A):
    def __init__(self):
        super().__init__()
        self.b=20
        print(self.b)

b1 = B()

#2
class Student:
    def __init__(self,name,rollnumber):
        self.name = name
        self.rollnumber = rollnumber
    
    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.rollnumber)

class Exam(Student):
    def __init__(self,name,rollnumber,mark1,mark2,mark3):
        super().__init__(name,rollnumber)
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3
        print("Marks:", self.mark1, self.mark2, self.mark3)
exam1 = Exam("abhi",1,85,90,95)
exam1.display()

#3
class Employee:
    def __init__(self):
        self.name = "abhinand"
        self.salary = 10000
        print("Name:", self.name)
        print("Salary:", self.salary)
class Manager(Employee):
    def __init__(self):
        super().__init__()
        self.department = "IT"
        print("Department:", self.department)
manager1 = Manager()

#4
class Vehicle:
    def __init__(self,make,model):
        self.make = make
        self.model = model

    def display_info(self):
        print("Make:", self.make)
        print("Model:", self.model)
class Car(Vehicle):
    def __init__(self,make,model,year):
        super().__init__(make,model)
        self.year = year

    def display_info(self):
        super().display_info()
        print("Year:", self.year)
car1 = Car("Toyota","Camry",2020)
car1.display_info()

#mutiple inheritance example
class A:
    def __init__(self):
        self.a = 1
    def method_a(self):
        print("Method A:", self.a)
class B:
    def __init__(self):
        self.b = 2
    def method_b(self):
        print("Method b:", self.b)
class C(A,B):  
    def __init__(self):
        A.__init__(self)
        B.__init__(self)
        self.c = 3
    def method_c(self):
        print("Method C:", self.c)
c1 = C()
c1.method_c()
c1.method_a()
c1.method_b()

#2
class Camera:
    def __init__ (self):
        self.mp=100
    def camera_info(self):
        print("Camera Megapixels:", self.mp)
class Phone:
    def __init__ (self):
        self.display = "amoled"
    def display_info(self):
        print("display quality:", self.display)
class Smartphone(Camera,Phone):
    def __init__ (self):
        Camera.__init__(self)
        Phone.__init__(self)
        self.os = "Android"
    def smartphone_info(self):
        print("Operating System:", self.os)
smartphone1 = Smartphone()
smartphone1.smartphone_info()
smartphone1.camera_info()
smartphone1.display_info()

#3
class Engine:
    def __init__ (self):
        self.power = "200hp"
    def engine_info(self):
        print("Engine Power:", self.power)
class Wheels:
    def __init__ (self):
        self.size = "18 inches"
    def wheels_info(self):
        print("Wheels Size:", self.size)
class Cars(Engine,Wheels):
    def __init__ (self):
        Engine.__init__(self)
        Wheels.__init__(self)
        self.type = "Sport"
    def cars_info(self):
        print("car Type:", self.type)
car1 = Cars()
car1.cars_info()
car1.engine_info()
car1.wheels_info()

#4
class Product:
    def __init__ (self,name,price):
        self.name = name
        self.price = price
    def product_info(self):
        print("Product Name:", self.name)
        print("Product Price:", self.price)
class Customer:
    def __init__ (self,customer_name,address):
        self.customer_name = customer_name
        self.address = address
    def customer_info(self):
        print("Customer Name:", self.customer_name)
        print("Customer Address:", self.address)
class Order(Product,Customer):
    def __init__ (self, name, price, customer_name, address, order_id):
        Product.__init__(self,name,price)
        Customer.__init__(self,customer_name,address)
        self.order_id = order_id
    def order_info(self):
        print("Order ID:", self.order_id)
order1 = Order("Laptop", 1000, "John Doe", "123 Main St", "ORD001")
order1.order_info()

#multilevel inheritance example
class A:
    def __init__(self):
        self.a = 1
    def display(self):
        print("a:", self.a)
class B(A):
    def __init__(self):
        super().__init__()
        self.b = 2
    def show(self):
        print("b:", self.b)
class C(B):
    def __init__(self):
        super().__init__()
        self.c = 3
    
    def dis(self):
        
        print("c:", self.c)

c1 = B()
c1.display()
c1.show()


#2
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Student(Person):
    def __init__(self, name, age, rollno, course):
        super().__init__(name, age)
        self.rollno = rollno
        self.course = course
    def student_info(self):
        print("Roll Number:", self.rollno)
        print("Course:", self.course)

class Result(Student):
    def __init__(self, name, age, rollno, course, marks1, marks2, marks3):
        super().__init__(name, age, rollno, course)
        self.marks1 = marks1
        self.marks2 = marks2
        self.marks3 = marks3
    def dis_info(self):
        total = self.marks1 + self.marks2 + self.marks3
        return total
    def result_info(self):
        total = self.dis_info()
        print("Total Marks:", total)
        print("Average:", total / 3)

# Example usage
result1 = Result("abhi", 21, 1, "Btech", 85, 90, 95)
result1.result_info()
result1.student_info()
result1.display_info()
#3
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
class Patient(Person):
    def __init__(self, name, age, patient_id, illness):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.illness = illness
    def show(self):
        print("Patient ID:", self.patient_id)
        print("Illness:", self.illness)
class Inpatient(Patient):
    def __init__(self, name, age, patient_id, illness, room_number, admission_date):
        super().__init__(name, age, patient_id, illness)
        self.room_number = room_number
        self.admission_date = admission_date
    def dis(self):
        print("Room Number:", self.room_number)
        print("Admission Date:", self.admission_date)
inpatient1 = Inpatient("abhi", 21, "P001", "Flu", "101", "2024-01-01")
inpatient1.display()
inpatient1.show()
inpatient1.dis()

#hierarchy inheritance example
class A:
    def __init__(self):
        self.a = 1
    def display_a(self):
        print("a:", self.a)
class B(A):
    def __init__(self):
        super().__init__()
        self.b = 2
    def display_b(self):
        print("b:", self.b)
class C(A):
    def __init__(self):
        super().__init__()
        self.c = 3
    def display_c(self):
        print("c:", self.c)
c1 = C()
c1.display_a()
c1.display_c()
b1 = B()
b1.display_a()
b1.display_b()

#2
class Room:
    def __init__ (self,room_no,customer_name):
        self.room_no = room_no
        self.customer_name = customer_name
    def show_details (self):
        print("Room Number:", self.room_no)
        print("Customer Name:", self.customer_name)
class DeluxeRoom(Room):
    def __init__ (self,room_no,customer_name,amenities):
        super().__init__(room_no,customer_name)
        self.amenities = amenities
    def display_amenities(self):
        print("Amenities:", self.amenities)
class SuiteRoom(Room):
    def __init__ (self,room_no,customer_name,services):
        super().__init__(room_no,customer_name)
        self.services = services
    def display_services(self):
        print("Services:", self.services)
deluxe1 = DeluxeRoom(101,"abhi",["WiFi","TV","Mini Bar"])   
deluxe1.show_details()
deluxe1.display_amenities()

#3


#hybrid inheritance example
class A:
    def __init__(self):
        self.a = 1
    def display_a(self):
        print("a:", self.a)
class B(A):
    def __init__(self):
        super().__init__()
        self.b = 2
    def display_b(self):
        print("b:", self.b)
class C(A):
    def __init__(self):
        super().__init__()
        self.c = 3
    def display_c(self):
        print("c:", self.c)
class D(B,C):
    def __init__(self):
        B.__init__(self)
        C.__init__(self)
        self.d = 4
    def display_d(self):
        print("d:", self.d)
d1 = D()
d1.display_a()
d1.display_b()
d1.display_c()
d1.display_d()

# Base Class
class Person:
    def _init_(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

# Single Inheritance (Person → Doctor)
class Doctor(Person):
    def _init_(self, name, age, patients_per_day):
        super()._init_(name, age)
        self.patients_per_day = patients_per_day

    def doctor_workload(self):
        return self.patients_per_day * 30    # monthly workload

    def doctor_salary(self):
        return self.patients_per_day * 50 * 30   # Rs.50 per patient

# Single Inheritance (Person → Nurse)
class Nurse(Person):
    def _init_(self, name, age, rounds_per_day):
        super()._init_(name, age)
        self.rounds_per_day = rounds_per_day

    def nurse_workload(self):
        return self.rounds_per_day * 30

    def nurse_salary(self):
        return self.rounds_per_day * 40 * 30   # Rs.40 per round

# Multiple Inheritance (Doctor + Nurse → Surgeon)
class Surgeon(Doctor, Nurse):
    def _init_(self, name, age, patients_per_day, rounds_per_day, surgeries_month):
        Doctor._init_(self, name, age, patients_per_day)
        Nurse._init_(self, name, age, rounds_per_day)
        self.surgeries_month = surgeries_month

    def surgeon_workload(self):
        return (self.doctor_workload() +
                self.nurse_workload() +
                self.surgeries_month)

    def surgeon_salary(self):
        return (self.doctor_salary() +
                self.nurse_salary() +
                self.surgeries_month * 2000)   # Rs.2000 per surgery

# Multilevel Inheritance (Surgeon → HeartSurgeon)
class HeartSurgeon(Surgeon):
    def _init_(self, name, age, patients_per_day, rounds_per_day, surgeries_month, heart_surgeries):
        super()._init_(name, age, patients_per_day, rounds_per_day, surgeries_month)
        self.heart_surgeries = heart_surgeries

    def total_workload(self):
        return self.surgeon_workload() + self.heart_surgeries

    def total_salary(self):
        return self.surgeon_salary() + (self.heart_surgeries * 5000)  # Rs.5000 per heart surgery


# ---------- MAIN PROGRAM ----------
hs = HeartSurgeon("Dr. Varsha", 30, 10, 5, 4, 2)

hs.display()
print("Monthly Workload :", hs.total_workload())
print("Monthly Salary  : Rs.", hs.total_salary())










        
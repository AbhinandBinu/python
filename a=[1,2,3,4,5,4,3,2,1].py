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
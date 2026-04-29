class Employee:
    def __init__(self, name, id, salary):
        self.name = name
        self.id = id
        self.salary = salary
    
    def increment_salary(self,per):
        self.salary+= (self.salary*per)/100
    
    def display(self):
        print(f"Employee[ID={self.id}, Name={self.name}, Salary={self.salary}]")
        

name = input("Enter you name: ")
id = int(input("Enter id: "))
salary = float(input("Enter salary: "))

incre = float(input("Enter salary increment percent: "))

emp = Employee(name, id, salary)
emp.increment_salary(incre)
emp.display()
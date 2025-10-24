raise_amount=0.5

class Employee:
    def __init__(self,first_name,last_name,salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary


    def apply_raise(self):
        self.salary=int(self.salary * raise_amount)



manager=Employee("mahmoud","ayman",5000)
emp_1 = Employee("Ahmed", "Mohamed", 50000)
emp_2 = Employee("Ali", "Mohamed", 20000)



print(manager.salary)
manager.apply_raise()
print(manager.salary)





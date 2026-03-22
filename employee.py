# Your code here
class Employee:
    def __init__(self,name,emp_id,salary,department):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
        self.department = department
    def get_details(self):
        return (f'[{self.emp_id}] {self.name} | {self.department} | ₹{self.salary}')
    def raise_amount(self,amount):
        if amount>0:
            self.salary=self.salary+amount
        else:
            print("Make sure amount should be greater than 0")
    def calculate_bonus(self):
        return  0.1* self.salary
    
class Manager(Employee):
    def __init__(self,name,emp_id,salary,department,team_size):
        super().__init__(name,emp_id,salary,department)
        self.team_size=team_size
    def calculate_bonus(self):
        return  0.2* self.salary
    def approve_leave(self,emp_name):
        print(f'{self.name} approved leave for {emp_name}')
        
class Intern(Employee):
    def __init__(self,name,emp_id,salary,department,mentor):
        super().__init__(name,emp_id,salary,department)
        self.mentor=mentor
    def calculate_bonus(self):
        return  0.05* self.salary
    def get_mentor(self):
        print(f"{self.name}'s mentor is {self.mentor}'")

employees = [
    Manager("Priya", "M001", 80000, "Engineering", 10),
    Employee("Rahul", "E001", 50000, "Engineering"),
    Intern("Amit", "I001", 20000, "Marketing", "Priya"),
    Manager("Sonia", "M002", 90000, "HR", 5),
    Intern("Sneha", "I002", 22000, "Design", "Sonia")
]  

for e in employees:
    print(f'{e.get_details()} -> Bonus : {e.calculate_bonus()}')

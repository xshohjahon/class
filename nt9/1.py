class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    
    def get_info(self):
        return f'{self.name} - umumit maoshi {self.salary}'

class Manager(Employee):
    def __init__(self, name, salary,team_size):
        super().__init__(name, salary)
        self.team_size=team_size
    
    def get_info(self):
        return f'{self.name} umumiy maoshi {self.salary} komandadagilar soni {self.team_size}'
    
class Intern(Employee):
    def __init__(self, name, salary,mentor):
        super().__init__(name, salary)
        self.mentor=mentor

    def get_info(self):
        return f"{self.name} umumiy maoshi {self.salary} mentorligi {self.mentor}"
    
e=Employee('ali',500)
m=Manager('vali',1200,5)
d=Intern('sobir',540,'bobur')

for i in [e,m,d]:
    print(i.get_info())
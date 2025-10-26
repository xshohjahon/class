class Person:
    def __init__(self,name,age):
        self.name=name
        self.__age=age

class Employee(Person):
    def __init__(self, name, age,jobtitle):
        super().__init__(name, age)
        self.job_title=jobtitle
    


toxir=Employee('Toxir',28,'programmer')
if hasattr(toxir,'salary'):
    print(toxir,'salary')
else:
    setattr(toxir,'salary','125$')

print(toxir.__dict__)
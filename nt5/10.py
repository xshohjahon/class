class Person:
    def __init__(self,name):
        self.name=name
    
    def introduce(self):
        return f'hello {self.name}'

class Worker:
    def hi(self):
        return 'hi worker'

class Engineer(Person,Worker):
    def  __init__(self, name):
        Person.__init__(self,name)
        Worker.__init__(self)

tom=Engineer('Tom')
print(tom.hi())
print(tom.introduce())


    
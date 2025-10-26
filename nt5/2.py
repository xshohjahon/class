class Animal:
    def __init__(self,name):
        self.name=name

    def move(self):
        print('Is it can ...?' \
        '1.run' \
        '2.fly')
        n=input(':')
        

    def eat(self):
        e=input('is it eat meat or grace:')
        return e
    
class Bird(Animal):
    def __init__(self, name):
        super().__init__(name)
    
    def fly(self):
        return 'it is can fly'

bird=Bird('calibri')

getattr(bird,'name')

print(bird.move())
print(bird.eat())
print(bird.fly())


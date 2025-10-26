class Computer:
    def __init__(self,ram,cpu):
        self.ram=ram
        self.__cpu=cpu
    
    
    @property
    def cpu(self):
        return self.__cpu
    
    @cpu.setter
    def cpu(self,new_cpu):
        self.__cpu=new_cpu
    
    @cpu.deleter
    def cpu(self):
        del self.__cpu
    


class Laptop(Computer):
    def __init__(self, ram, cpu,weight):
        super().__init__(ram, cpu)
        self.weight=weight

hp=Laptop(8,512,1)

print(hp.__dict__)

if hasattr(hp,'display'):
    delattr(hp,'display')
else:
    print('bunaqa atrtibut yo')


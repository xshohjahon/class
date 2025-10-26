class Transport:
    def __init__(self,name,speed,capacity):
        self.__name=name
        self.__speed=speed
        self.__capacity=capacity

        self.fun_speed()


    @property
    def speed(self):
        return self.__speed
    @speed.setter
    def speed(self,new_speed):
        self.__speed=new_speed
    
    def fun_speed(self):
        if 0 <= self.__speed <= 400:
            return self.__speed
        else:
            raise ValueError('Error')
    
    def get_info(self):
        return f'transport {self.__name} runs at {self.__speed} km\h'
    
    
class Car(Transport):
    def __init__(self, name, speed, capacity):
        super().__init__(name, speed, capacity)
    
    def get_info(self):
        return f'Car {self.__name} runs at {self.__speed} km\h'

class Bus(Transport):
    def __init__(self, name, speed, capacity):
        super().__init__(name, speed, capacity)
    
    def get_info(self):
        return f'Bus {self.__name} runs at {self.__speed} km\h'
    

c=Car('BMW',250,5)
b=Bus('MAN',150,45)

c.speed=300

print(getattr(b,'_Transport__capacity'))

setattr(b,'color','white')

print(hasattr(b,'color'))

delattr(b,'color')


        
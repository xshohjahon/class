class Engine:
    def __init__(self,enigne_power):
        self.enigne_power=enigne_power

class Body:
    def __init__(self,color):
        self.color=color

class Car(Engine,Body):
    def __init__(self, enigne_power,color):
        Engine.__init__(self,enigne_power)
        Body.__init__(self,color)
    
malibu=Car('450','black')
print(malibu.__dict__)

class Appliance:
    def power_on(self):
        return 'qurilma ishga tushdi'

class Warmachine(Appliance):
    def power_on(self):
        return 'Kir yuvish mashinasi ishga tuhsdi'


m=Warmachine()
print(m.power_on())

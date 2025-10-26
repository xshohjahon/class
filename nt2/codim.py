class Xodim:
    def __init__(self,ism,maosh):
        self.ism=ism 
        self.maosh=maosh
    def malumot(self):
        print(f"Xodim {self.ism} oyiga {self.maosh}$ oladi")

bobur=Xodim('Bobur',200)

bobur.malumot()
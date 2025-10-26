class Savat:
    def __init__(self,mahsulot,miqdor):
        self.mahsulot=mahsulot
        self.miqdor=miqdor
    def malumot(self):
        print(f"Savatni ichida {self.mahsulot} bor va uning miqdori {self.miqdor} kg")

olma=Savat('Olma',5)
behi=Savat('Behi',3)

olma.malumot()
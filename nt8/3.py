class Mahsulot:
    def __init__(self,nom,narx):
        self.__nom=nom
        self.__narx=narx

    @property
    def nom(self):
        return self.__nom
    @nom.setter
    def nom(self,new_nom):
        self.__nom = new_nom
    
    @property
    def narx(self):
        return self.__narx
    @narx.setter
    def narx(self,new_narx):
        self.__narx=new_narx
    
    def __gt__(self,value):
        return self.__narx>value.narx
    def __lt__(self,value):
        return self.__narx<value.narx
    def __bool__(self):
        return self.__narx>0
    def __del__(self):
        print(f'{self.__nom} ochirildi')

class Elektronika(Mahsulot):
    def __init__(self, nom, narx,brend):
        super().__init__(nom, narx)
        self.__brend=brend

    @property
    def brend(self):
        return self.__brend
    @brend.setter
    def brend(self,new_brend):
        self.__brend=new_brend
    
    def __gt__(self, value):
        return super().__gt__(value) == value.narx

telefon=Elektronika('tel',500,'Samsung')
planshet=Mahsulot('planshet',300)
print(telefon>planshet)
print(telefon<planshet)
print(bool(telefon))
print(hash(telefon))
del telefon



        


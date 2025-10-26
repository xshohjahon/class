class Kitob:
    def __init__(self,nom,muallif,yil):
        self.__nom=nom
        self.__muallif=muallif
        self.__yil=yil
    
    @property
    def nom(self):
        return self.__nom
    @nom.setter
    def nom(self,new_nom):
        self.__nom=new_nom
    
    @property
    def muallif(self):
        return self.__muallif
    @muallif.setter
    def muallif(self,new_muallif):
        self.__muallif=new_muallif
    @property
    def yil(self):
        return self.__yil
    @yil.setter
    def yil(self,new_yil):
        self.__yil=new_yil
    

    
    def __str__(self):
        return f'Nomi:{self.__nom},Muallif:{self.__muallif},Yil:{self.__yil}'
    def __repr__(self):
        return (self.__nom,self.__yil,self.__muallif)
    def __bool__(self):
        return bool(self.__nom and self.__muallif)
    def __hash__(self):
        return hash(self.__nom)
    def __del__(self):
        return (f'{self.__nom} ocirildi')

class Ilmiykitob(Kitob):
    def __init__(self, nom, muallif, yil,fan):
        super().__init__(nom, muallif, yil)
        self.__fan=fan
    
    @property
    def fan(self):
        return self.__fan
    @fan.setter
    def fan(self,new_fan):
        self.__fan=new_fan
        
    def __str__(self):
        return super().__str__()+f'IlmitKitob:{self.__fan}'


    
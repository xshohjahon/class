class Talaba:
    def __init__(self,ism,baho):
        self.__ism=ism
        self.__baho=baho
    
    @property
    def ism(self):
        return self.__ism
    @ism.setter
    def ism(self,new_ism):
        self.__ism=new_ism
    
    @property
    def baho(self):
        return self.__baho
    @baho.setter
    def baho(self,new_baho):
        self.__baho=new_baho
    
    def __eq__(self, value):
        return self.__baho==value.baho
    def __ne__(self, value):
        return self.__baho!=value.baho
    def __bool__(self):
        return self.__baho>60
    def __hash__(self):
        return hash((self.__baho,self.__ism))
    def __del__(self):
        print(f'obyekt ochirildi {self.__ism}')
    
class Magistratura(Talaba):
    def __init__(self, ism, baho,desertatsiya):
        super().__init__(ism, baho)
        self.__desertatsiya=desertatsiya
    
    @property
    def desertatsiya(self):
        return self.__desertatsiya
    @desertatsiya.setter
    def desertatsiya(self,value):
        self.__desertatsiya=value

t=Talaba('ali',4)
m=Magistratura('vali',90,'AI')
print(t==m)
print(t!=m)
print(bool(t))
print(hash(t))
del t



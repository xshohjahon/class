class Vihece:
    def __init__(self,brand,model):
        self._brand=brand
        self._model=model
    
    @property
    def model(self):
        return self._model
    
    @model.setter
    def model(self,new_brand=None):
        self._model=new_brand

    @model.deleter
    def model(self):
        del self._model
    
    


class Car(Vihece):
    def __init__(self, brand, model,prize):
        super().__init__(brand, model)
        self.prize=prize



byd=Car('Byd','GT8',10000)

print(hasattr(byd,'model'))
del byd.model
if hasattr(byd,'model')==False:
    raise ValueError('model ochirildi')





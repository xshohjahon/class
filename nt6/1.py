class Device:
    def __init__(self,brand,price,model):
        self.__brand=brand
        self.__price=price
        self.__model=model
        
        self.f_brand()
        self.f_price()

        
    
    def f_brand(self):
        for i in self.__brand:
            if i.isdigit():
                raise ValueError('brandga toliq matn')
        
    def f_price(self):
        if int(self.__price)<0:
            raise ValueError('price 0 dan katta bolishi kerak')

    def get_info(self):
        return f"brand:{self.__brand},price:{self.__price} , Model:{self.__model}"
      

                

    @property
    def fun_brand(self):
        return self.__brand
    @fun_brand.setter
    def fun_brand(self,new_brand):
        self.__brand=new_brand
    
    @fun_brand.deleter
    def fun_brand(self):
        del self.__brand
    
    @property
    def fun_price(self):
        return self.__price
    @fun_price.setter
    def fun_price(self,new_price):
        self.__price=new_price
    
    @fun_price.deleter
    def fun_price(self):
        del self.__price
    
class Phone(Device):
    def __init__(self, brand, price, model):
        super().__init__(brand, price, model)

class Laptop(Device):
    def __init__(self, brand, price, model):
        super().__init__(brand, price, model)

p=Phone('samsung',900,'galaxy')
l=Laptop('V',600,'xps132')

print(p.get_info())
print(l.get_info())

p.fun_price=950

setattr(p,'color','black')
print(p.color)

print(hasattr(l,'color'))

delattr(p,'color')



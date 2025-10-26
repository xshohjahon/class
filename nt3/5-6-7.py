class Product:
    def __init__(self,name,description,price,quantily):
        self._name=name
        self._description=description
        self.__price=price
        self.__quantily=quantily
    def to_dict(self):
        d={
            'name':self._name,
            'description':self._description,
            'prize':self.__price,
            'qunatily':self.__quantily
        }
        return d
    
    def dollar_to_som(self,som=12300):
        d=int(self.__price.replace('$',''))
        return d*som
    def credit(self,n=None,som=12300):
        d=int(self.__price.replace("$",''))
        return f"credit :{(d*som)/n}"

    
    
laptop=Product('Victus','new',"650$",12)
print(laptop.to_dict())
print(laptop.dollar_to_som())
print(laptop.credit(12))
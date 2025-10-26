class School:
    def __init__(self,name,phone,email,address):
        self.name=name
        self.phone=phone
        self.email=email
        self.address=address

toxir=School('Toxir','+998993247746','toxir@gmail.com','Fergana')
key = ['name', 'price', 'phone', 'email', 'quantity', 'address', 'last_name']
value=[]
for i in key:
    value.append(getattr(toxir,i,'Bunday key mavjud emas'))

print(value)





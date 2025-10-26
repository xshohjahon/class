class School:
    def __init__(self,name,phone,email,address):
        self.name=name
        self.phone=phone
        self.email=email
        self.address=address
toxir=School('Toxir','+998993247746','toxir@gmail.com','Fergana')
keys = {
   'name': "55-maktab",
   'price': 45000,
   'phone': "+998991234567",
   'email': "scholl55@gmail.com",
   'quantity': 15,
   'address': 'Fergana',
   'last_name': "Toxirov"
}
for i,j in keys.items():
    if i in toxir.__dict__.keys():
        setattr(toxir,i,j)

print(toxir.__dict__)

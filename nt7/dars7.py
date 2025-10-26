# class Cord:
#     def __init__(self,lon,lat):
#         self.lon=lon
#         self.lat=lat
    
#     def get_info(self)->dict:
#         return {
#             'lon':lon,
#             'lat':lat
#         }
# class Weather:
#     def __init__(self,id,main,description,icon):
#         self.id=id
#         self.main=main
#         self.description=description
#         self.icon=icon
    
#     def get_info(self):
#         return{
#             'id':self.id,
#             'main':self.main,
#             'description':self.description,
#             'icon':self.icon

#         }
    
# class Main:
#     def __init__(self,temp,feels_like,temp_min,temp_max,pressure,humidity,sea_level,grnd_level):
#         self.temp=temp
#         self.feels_like=feels_like
#         self.temp_min=temp_min
#         self.temp_max=temp_max
#         self.pressure=pressure
#         self.humidity=humidity
#         self.sea_level=sea_level
#         self.grnd_level=grnd_level

#     def get_info(self):
#         return{
#             "temp": self.temp,
#             "feels_like": self.feels_like,
#             "temp_min": self.temp_min,
#             "temp_max": self.temp_max,
#             "pressure": self.pressure,
#             "humidity": self.humidity,
#             "sea_level": self.sea_level,
#             "grnd_level": self.grnd_level
#         }

# class Wind:
#     def __init__(self,speed,deg,gust):
#         self.speed=speed
#         self.deg=deg
#         self.gust=gust
    
#     def get_info(self):
#         return {
#             'speed':self.speed,
#             'deg':self.deg,
#             'gust':self.gust
#         }

# class Rain:
#     def __init__(self,h1):
#         self.h1=h1
    
#     def get_info(self):
#         return{
#             '1h':self.h1
#         }
    
# class Clouds:
#     def __init__(self,all):
#         self.all=all
    
#     def get_info(self):
#         return {
#             'all':self.all
#         }
# class Sys:
#     def __init__(self,type,id,country,sunrise,sunset):
#         self.type=type
#         self.id=id
#         self.country=country
#         self.sunrise=sunrise
#         self.sunset=sunset

#     def get_info(self):
#         return {
#             "type": self.type,
#             "id": self.id,
#             "country": self.country,
#             "sunrise": self.sunrise,
#             "sunset": self.sunset
#         } 

# class Obhavo:
#     def __init__(self,coord:Cord,weather:Weather,base,main:Main,vissiblty,wind:Wind,rain:Rain,clouds:Clouds,dt,sys:Sys,timezone,id,name,cod):
#         self.coord=coord
#         self.waether=weather
#         self.base=base
#         self.main=main  
#         self.vissiblty=vissiblty
#         self.wind=wind
#         self.rain=rain
#         self.clouds=clouds
#         self.dt=dt
#         self.sys=sys
#         self.timezone=timezone
#         self.id=id
#         self.name=name
#         self.cod=cod
    
class Company:
    def __init__(self, company_name, job):
        self.__company_name = company_name
        self.__job = job

    def to_dict(self):
        return {
            'company_name': self.__company_name,
            'job': self.__job
        }


class Address:
    def __init__(self, city, street, home):
        self.__city = city
        self.__street = street
        self.__home = home

    def to_dict(self):
        return {
            'city': self.__city,
            'street': self.__street,
            'home': self.__home
        }


class User:
    def __init__(self, id, username, phones: list, emails: list, address: Address, workplace: list[Company]):
        self.id = id
        self.username = username
        self.phones = phones
        self.emails = emails
        self.address = address
        self.workplace = workplace


user1 = User(
    1,
    'toxir',
    ['+998', '+999'],
    ['t@gmail.com', 'k@gmail.com'],
    Address('MagicCity', 'Toshkent kochasi', '47'),
    [Company('Nt', 'Manager'), Company('Yandex', 'Adminstrator')]
)


for key, value in user1.__dict__.items():
    if type(value) is Address:
        print(key.title())
        for k, v in value.to_dict().items():
            print(f'----> {k}: {v}')
    elif type(value) is list:
        if len(value) > 0 and type(value[0]) is Company:
            print('Company')
            for company in value:
                for k, v in company.to_dict().items():
                    print(f'----> {k}: {v}')
                print()
    else:
        print(key.title(), value)


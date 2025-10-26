class Product:
    def __init__(self, name, price, quantity):
        self.__name = name
        self.__price = price
        self.__quantity = quantity
        self.__check_values()

    def __check_values(self):
        if not isinstance(self.__price, (int, float)):
            raise ValueError("Narx son bo‘lishi kerak")
        if self.__price <= 0:
            raise ValueError("Narx 0 dan katta bo‘lishi kerak")
        if not isinstance(self.__quantity, int):
            raise ValueError("Miqdor butun son bo‘lishi kerak")
        if self.__quantity < 0:
            raise ValueError("Miqdor manfiy bo‘lmasin")

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, new_name):
        self.__name = new_name

    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self, new_price):
        self.__price = new_price
        self.__check_values()

    @property
    def quantity(self):
        return self.__quantity
    @quantity.setter
    def quantity(self, new_quantity):
        self.__quantity = new_quantity
        self.__check_values()

    def to_dict(self):
        return {
            "name": self.__name,
            "price": self.__price,
            "quantity": self.__quantity
        }


class Category:
    def __init__(self, name, products: list):
        self.__name = name
        self.__products = products

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, new_name):
        self.__name = new_name

    @property
    def products(self):
        return self.__products
    @products.setter
    def products(self, new_products):
        self.__products = new_products

    def to_dict(self):
        return {
            "name": self.__name,
            "products": [product.to_dict() for product in self.__products]
        }


class Address:
    def __init__(self, city, street, home):
        self.__city = city
        self.__street = street
        self.__home = home

    def to_dict(self):
        return {
            "city": self.__city,
            "street": self.__street,
            "home": self.__home
        }


class Store:
    def __init__(self, name, address: Address, categories: list):
        self.__name = name
        self.__address = address
        self.__categories = categories

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, new_name):
        self.__name = new_name

    @property
    def address(self):
        return self.__address
    @address.setter
    def address(self, new_address):
        self.__address = new_address

    @property
    def categories(self):
        return self.__categories
    @categories.setter
    def categories(self, new_categories):
        self.__categories = new_categories

    def to_dict(self):
        return {
            "name": self.__name,
            "address": self.__address.to_dict(),
            "categories": [category.to_dict() for category in self.__categories]
        }


store = Store(
    "MegaMart",
    Address("Samarqand", "Registon", "15"),
    [
        Category("Ichimliklar", [
            Product("Cola", 9000, 20),
            Product("Fanta", 8500, 15)
        ])
    ]
)


for key, value in store.to_dict().items():
    if isinstance(value, dict):
        print(f"{key.title()}:")
        for k, v in value.items():
            print(f"   ---> {k.title()}: {v}")
    elif isinstance(value, list):
        print(f"{key.title()}:")
        for item in value:
            print(f"   ---> Category: {item['name']}")
            for p in item['products']:
                print(f"       ---> Product: {p['name']}")
                print(f"            Price: {p['price']}")
                print(f"            Quantity: {p['quantity']}")
            print()
    else:
        print(f"{key.title()}: {value}")

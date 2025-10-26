class Book:
    def __init__(self,title,genre,pages):
        self.__title=title
        self.__genre=genre
        self.__pages=pages
        self.fun_pages

    def fun_pages(self):
        if self.__pages==True:
            if len(int(self.__pages))<=0:
                raise ValueError('Sahifalar soni 0 dan kop bolishi kerak')
        else:
            raise ValueError('saxifa int bolishi kerak')
    
    @property
    def title(self):
        return self.__title
    @title.setter
    def title(self,new_title):
        self.__title=new_title

    
    @property
    def genre(self):
        return self.__genre
    @genre.setter
    def genre(self,new_genre):
        self.__genre=new_genre

    
    @property
    def pages(self):
        return self.__pages
    @pages.setter
    def pages(self,new_pages):
        self.__pages=new_pages
    
    def fun_pages(self):
        if self.__pages==True:
            if len(int(self.__pages))<=0:
                raise ValueError('Sahifalar soni 0 dan kop bolishi kerak')
        else:
            raise ValueError('saxifa int bolishi kerak')


class Author:
    def __init__(self,name,books:list):
        self.__name=name
        self.__books=books

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,new_name):
        self.__name = new_name
    @property
    def books(self):
        return self.__books
    @books.setter
    def books(self,new_books):
        self.__books=new_books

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
    

class Libary:
    def __init__(self,name,address:Address,books:Book):
        self.__name=name
        self.__address=address
        self.__books=books
    
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,new_name):
        self.__name=new_name
    
    @property
    def address(self):
        return self.__address
    @address.setter
    def address(self,new_add):
        self.__address=new_add
    
    @property
    def books(self):
        return self.__books
    @books.setter
    def books(self,new_books):
        self.__books=new_books

l=Libary(
    'Ziyo',
    Address('Namangan','Bobur k',12),
    [
        Book('c++ code','coding',12),
        Book('sherlock','detektiv',500)
    ]
)

for key, value in l.__dict__.items():
    if isinstance(value, Address):
        print(f"{key.title()}:")
        for k, v in value.to_dict().items():
            print(f"   ---> {k.title()}: {v}")

    elif isinstance(value, list):
        if len(value) > 0 and isinstance(value[0], Book):
            print("Books:")
            for book in value:
                print(f"   ---> Title: {book.title}")
                print(f"   ---> Genre: {book.genre}")
                print(f"   ---> Pages: {book.pages}")
                print()
    else:
        print(f"{key.title()}: {value}")    


        
            
    






        



    

        


    
        
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author

kitob=Book('otkan kunlar',None)

setattr(kitob,'year',1998)
delattr(kitob,'year')
print(hasattr(kitob,'year'))
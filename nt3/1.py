class Book:
    def __init__(self,title):
        self.title=title
    
kitob=Book('otkan kunlar')
print(getattr(kitob,'title',None))
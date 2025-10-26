class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author


kitob=Book('otkan kunlar',None)
if hasattr(kitob,'prize'):
    print(getattr(kitob,'prize'))

print('Narxi belgilanmagan')
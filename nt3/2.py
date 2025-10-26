class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author


kitob=Book('otkan kunlar',None)
setattr(kitob,'author','Ali')
print(getattr(kitob,'author'))

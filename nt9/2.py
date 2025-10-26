class Course:
    def __init__(self,title,duration):
        self.title=title
        self.duration=duration
    
    def __str__(self):
        return f'{self.title} ({self.duration} soat)'
    
class OnlineCourse(Course):
    def __init__(self, title, duration,platform):
        super().__init__(title, duration)
        self.platform=platform
    
    def __str__(self):
        return f'{self.title} ({self.duration} soat) platforma:{self.platform}'
    
class Student:
    def __init__(self,name,course:list[Course]):
        self.name=name
        self.course=course


    def add_course(self,value:list):
        self.course.append(value)
        return self.course


c1=Course('Python',40)
c2=OnlineCourse('Django',60,'Udemy')
s=Student('ali',[c1])
s.add_course(c2)
 
print(s)
for i in s.course:
    print(i)
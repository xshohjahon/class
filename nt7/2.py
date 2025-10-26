class Student:
    def __init__(self,name,grapes):
        self.__name=name
        self.__grapes=grapes
        self.fun_grap()
        self.to_dict()
    
    def to_dict(self):
        return {
            'name': self.__name,
            'grapes': self.__grapes
        }
    
    def fun_grap(self):
        if 1<=self.__grapes<=5:
            return self.__grapes
        else:
            raise ValueError('Error')
    
    @property
    def grapes(self):
        return self.__grapes
    @grapes.setter
    def grapes(self,new_grapes):
        self.__grapes=new_grapes
    
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,new_name):
        self.__name=new_name
    
class Teacher:
    def __init__(self,name,subject):
        self.__name=name
        self.__subject=subject
        self.to_dict()
    
    def to_dict(self):
        return {
            'name': self.__name,
            'subject': self.__subject
        }

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,new_name):
        self.__name=new_name

    @property
    def subject(self):
        return self.__subject
    @subject.setter
    def subject(self,new_subject):
        self.__subject=new_subject
    
class School:
    def __init__(self,name,address,teachers:list,students:list):
        self.__name=name
        self.__address=address
        self.__teachers=teachers
        self.__students=students
        self.to_dict()
    
    def to_dict(self):
        return {
            'name': self.__name,
            'address': self.__address,
            'teachers': [teacher.to_dict() for teacher in self.__teachers],
            'students': [student.to_dict() for student in self.__students]
        }

    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,new_name):
        self.__name=new_name

    @property
    def teachers(self):
        return self.__teachers
    @teachers.setter
    def teachers(self,new_teachers):
        self.__teachers=new_teachers

    @property
    def students(self):
        return self.__students
    @students.setter
    def students(self,new_students):
        self.__students=new_students
    
    @property
    def address(self):
        return self.__address   
    @address.setter
    def address(self,new_address):
        self.__address=new_address
    

l=School(
    'International School', 
    '123 navaoi, Tashkent', 
    [
        Teacher('Ali', 'Math'),
        Teacher('toxir', 'physical')
    ], 
    [
        Student('sobir', 4),
        Student('anvar', 5)
    ]
)
for key, value in l.__dict__.items():
    if isinstance(value, list):
        print(f"{key}:")
        for item in value:
            if hasattr(item, "to_dict"):
                for k, v in item.to_dict().items():
                    print(f"   ---> {k.title()}: {v}")
                print()  
            else:
                print(f"   ---> {item}")
    else:
        print(f"{key.title()}: {value}")

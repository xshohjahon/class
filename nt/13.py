def addmassiv(text:str):
    a=[]
    for i in text:
        if i.isdigit()==True:
            if int(i)%2==0:
                a.append(int(i))
    return a

text = '590ds22s6f45fsffd12s84'
print(addmassiv(text))

            
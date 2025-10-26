def addition(num:list):
    add=1
    for i in num:
        if i.isdigit()==True:
            add*=int(i)
    return add


numbers = ['1', '3', '1', 'd', '3', '5', 'o', '9']
print(addition(numbers))

def su(num:list):
    sum=0
    for i in num:
        if str(i).isdigit()==True:
            sum+=int(i)
    return sum




numbers = [1, 3, 1, 'd', 3, 5, 'o', 9]


print(su(numbers))

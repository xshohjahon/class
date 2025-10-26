a=int(input(':'))
b=int(input(':'))
c=input('+/*- ==')
if c=='+':
    print(a+b)
elif c=='-':
    print(a-b)
elif c=='*':
    print(a*b)
elif c=='/':
    if b==0:
        raise ValueError('nolga bolib bolmaydi')
    print(a/b)
else:
    raise ValueError('+-*/ ni togir kirit')



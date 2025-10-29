def add_two_numbers(num1, num2):
    c=0
    res=0
    power=0
    while num1>0 or num2>0:
        d1=num1%10
        d2=num2%10
        temp=d1+d2+c
        x=temp%10
        res=x*(10**power)+res
        c=temp//10
        num1=num1//10
        num2=num2//10
        power+=1
    if c==1:
        res=c*(10**power)+res
        return res
    else:
        return res

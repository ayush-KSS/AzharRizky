n=int(input())
sume,sumo=0,0
while n>0:
    digit=n%10
    if digit%2==0:
        sume+=digit
    else:
        sumo+=digit
    n//=10
print(sume,sumo)

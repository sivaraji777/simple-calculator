def sum(x,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    if y!=0:
        return x/y
    return "not div by zero"
print('calculation choice:')
print('1.add','2.sub','3.mul','4.div')
ch=int(input('enter your choice:'))
n1=float(input('enter no1:'))
n2=float(input('enter no2:'))
if ch==1:
    print('add is:',sum(n1,n2))
elif ch==2:
    print("sub is:",sub(n1,n2))
elif ch==3:
    print('mul is:',mul(n1,n2))
elif ch==4:
    print('div is:',div(n1,n2))
else:
    print('invalid choice')
git init
git add .
git commit -m "first commit"

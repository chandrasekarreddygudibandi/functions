#functions
#a function is block of organized, the reuseable to that is used to perform a single or mutiple task
#python gives in built like print,you can make on function also this are called user define functions
#function blocks begin with the key word def followed by function name and paranthies(())
'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)
a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)
a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)
#function
def caluclate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
a = int(input())
b = int(input())
caluclate(a,b)

def caluclate(a,b):
    print("the integer division is",a//b)
    print("the power is",a**b)
    print("the modules is",a%b)
a = int(input())
b = int(input())
caluclate(a,b)


while True:
    def caluclate(a,b):
        print("the integer division is",a//b)
        print("the power is",a**b)
        print("the modules is",a%b)
    a = int(input())
    b = int(input())
    caluclate(a,b)


def caluclate(a,b):
    print("the integer division is",a//b)
    print("the power is",a**b)
    print("the modules is",a%b)
    caluclate(a,b)
a = int(input())
b = int(input())
caluclate(a,b)


def fullname():
    fname=input()
    lname=input()
    print((fname+" "+lname).title())
    fullname()
fullname()


def task(a,b,c):
    if c == 1:
        print(a+b)
    elif c == 2:
        print(a-b)
    else:
        print(a*b)
a = int(input())
b = int(input())
c = int(input())
task(a,b,c)


def task(a,b):
    for i in range(1,a+1):
        print("Per person :",b//a)
a = int(input())
b = int(input())
task(a,b)



#Difference between print and return
def add(a,b):
    print(a+b)
add(4,5)


def add(a,b):
    return(a+b)
print(add(2,3))


def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
add(a,b)


def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c
    return d
    return e
print(add(a,b))


def add(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c,d,e
print(add(a,b))'''

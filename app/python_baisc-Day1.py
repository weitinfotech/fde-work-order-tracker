print('12354');print("45698")

print("meri zindagi", end='   ')
print("mazedar hai")
print(6+5)
print(126478 + 2)
print("I am" , 36, "years old")

k=5
L="Dipu"
l=4.16

print(type(k))
print(type(L))
print(type(l))
x= str(4)
y= int("3")
z= float(3)
print(x);print(y);print(z)


abc=87
_abc=98
av="code"
_abc=76
print(abc);print(_abc);print(av)    
abv_sgd=35
ABV_sgd=398
print(abv_sgd)
print(ABV_sgd)

#x,y,z="zindgi","na","milegi","dubara" - ValueError: too many values to unpack (expected 3)
x,y,z="zindgi","na","milegi"
print(x)
print(y)
print(z)

#y,z,k,m="lol" # not enough values to unpack (expected 4, got 3)
y,z,k="lol" 
print(y);print(z);print(k)
y=z=k="lol" 
print(y);print(z);print(k)

#Unpack a Collection
fruits=["apple","orange","banana"]
x,y,z=fruits
print(x,y,z) 
fruits=["apple ","orange ","banana"]
x,y,z=fruits
print(x  +y+z) 

z= 7 #can only concatenate str (not "int") to str
#print(x  +y+z) @can only concatenate str (not "int") to str
print (x+y,z)

#Global Variables
x="chimpus"

def myfuncaldsh():
    print("I love", x)

myfuncaldsh()

y="shimpu"

def funcion1():
    y="chinku"
    print("I to love ji ", y ,"ji")

funcion1()

print("Hello ",y,"ji")

#Global VAribale inside the function
def sonufuntionji():
    global y
    y="chinku"

sonufuntionji()
print("Hello ",y,"ji")

x=100j

print(type(x))

#list
x= ["a","b","c"]

#tuple
x=("a","b","c")

#set
x={"a","b","c"}

#bytes
x=b"Hello"

print(x)

#bytearray

x=bytearray(5)

import random

print(random.randrange(1,10))

for x in "Dipesh":
    print(x)

txt="This is my life"
print("my" in txt)

if "my" in txt:
    print("isme hai")

print(txt[:6])

price=26545

txt=f"This is my phone price - {price:2f}"

print(txt)

txt=f"This is my phone price - {800 + 2000}"

print(txt)

print(bool("Hello"))
print(bool(0))

x = 15
y = 4

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)
print(x ** y)
print(x // y)

number = []

x=["apple","banana"]
y=["apple","banana"]
z=x

print(x is z)
print(y is not x)
print(x==y)

text = "Hello World"

print("H" in text)
print("hello" in text)
print("z" not in text)

mylist = list(("apple", "banana", "cherry",123,456))
print(mylist)
print(type(mylist))

#python tuple

fruits=("apple","orange","blue","santra", "chingus")

(seer, at, *home) =fruits

print(seer)
print(at)
print(home)
print(type(home))


#Set
thisset={"apple","banana",True,1,2}
#True and 1 is same- False and 0 is same
#dixtionary like json
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "year": 2020
}
print(thisdict)
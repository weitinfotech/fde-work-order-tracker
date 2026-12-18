#Modules
from Module import fibo as tico
#from Module.fibo  import *

tico.fib1(20)
fiblist=tico.fib2(20)
print(fiblist)

print(tico.__name__)
#inbuilt Module
import sys

sys.path.append


#function

def stingify(num:int) -> int:
    return str(num)

print(stingify(1452))

from collections.abc import Iterator

def gen(n:int) -> Iterator[int]:
   i=0
   while i<n:
       yield i
       i+=1


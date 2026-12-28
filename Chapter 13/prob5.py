from functools import reduce
l = [32, 655 ,775 ,981, 325 ,154, 895, 645]

def greater (a, b):
    if (a>b):
        return a
    return b 

print(reduce(greater, l))


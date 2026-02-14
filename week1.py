#write a fucntion sum.two() that takes two numbers and return the sum add of these
#Ex: sum_two (5,7)=12
def sum_two(a,b):
    return a+b


print (sum_two(5,7))

#write a function names greater() that takes the two parameter and returns the larger one
#grater (3,7)=7

def greater(a,b):
    if a > b:
        return a
    else:
        return b
print (greater(3,7))

def sum_count(f):
    total=0
    for a in range(f+1):
        total =total + a
    return total
result = sum_count(5)
print(result)
def sum_list(C):
    total=0
    for a in C:
        total =total + a
    return total
result = sum_list(10)
print(result)

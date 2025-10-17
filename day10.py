#list comprehension
double = [x*2 for x in range(1,11)]
triple = [y*3 for y in range(1,11)]
sqr = [z*z for z in range(1,11)]


print(double)
print(triple)
print(sqr)
# for strings
names = ["mahesh","virat","sweety","bhAAi"]
names = [name.upper() for name in names]
print(names)  
names = ["mahesh","virat","sweety","bhAAi"]
names = [name[0] for name in names]
print(names)  
#if condition
x = [-1,2,3,-4,5,6,7,-8,9,10]
y = [f for f in x if f>=0]
print(y)
x = [-1,2,3,-4,5,6,7,-8,9,10]
y = [f for f in x if f%2==0]
print(y)
x = [-1,2,3,-4,5,6,7,-8,9,10]
y = [f for f in x if f>=1]
print(y)
fruits = ["Apple","banana","mango","grapes"]
copy = [fruit for fruit in fruits if "an" in fruits]
print(copy)
#functions
def add(x,y):
  print(x+y)
add(1,2)
#default arguments
def show(start,end=10):
  for i in  range(start,end):
      print(i,end="")
show(0)
#keyword arguments
def hellow(first,last):
   print(f" Hii {first} are you  doing {last} ")

hellow("mahesh", "gym")
#eg2
def key(name,age,study,percentage):
   print(f"my name is {name} ")
   print(f"i am {age} years old")
   print(f"now i am studying {study} 3rd year ")
   print(f"i got {percentage} this semister ")
key("mahesh","20","BTech","8.64")
#arbitary
def add(*nums):
   total=0
   for i in nums:
      total+=i
   print(total)


print(add(1,2,3))
#arbitary
def arbit(*arbs):
   for i in arbs:
     print(i,end=" ")
      
arbit("mahesh","20","python","bro")
#kwargs
def kwarg(**kwar):
   for value in kwar.values():
      print(value)
kwarg(name="mahesh",
      age="20",
      study="btech",
      intrest="learning")
def kwarg(**kwar):
   for keys in kwar.keys():
      print(keys)
kwarg(name="mahesh",
      age="20",
      study="btech",
      intrest="learning")
def kwarg(**kwar):
   for key,values in kwar.items():
      print(f"{key}:{values}")
kwarg(name="mahesh",
      age="20",
      study="btech",
      intrest="learning")

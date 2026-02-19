import random


b=('eats','drinks','sings','dances')
c=("on jamuna","on the roof","in the river","in the jungle")
print("welcome to funny sentence generator")

a=input("please enter the name:")
print(a,random.choice(b),random.choice(c))
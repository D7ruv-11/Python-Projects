import random
var=(input("enter your name:"))
var2=(input("enter your name:"))
var3=random.randint(0,101)
if var3<=20:
    print("your are not made for  each other")
elif var3<=60 and var3>20:
    print("kam chal sakta hai!") 
elif var3<=90 and var3>60:
    print("you cangive it a try!")
else:
    print("have babies")
print("love percentage=",var3,"%") 
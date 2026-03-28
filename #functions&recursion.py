#function and recursion
#function==> group of satements that perform a specific task
#function is used to reduce the redundency
'''def clc_sum(a,b):   #function defination
    return a+b
sum=clc_sum(4,8)   #function call ; arguements
print(sum)'''
#function for average of 3 numbers
'''def  avg(a,b,c):
    return a+b+c/3
average= (avg(3,4,5))
print(average)'''
#built in fun ==> print(),len(),type(),range()
#default parameters 
'''def cal(a,b=3):    #default argument always follows the undefined aurgement  
    mul=a*b
    print(mul)
    return mul
cal(4)
'''
#write a function to print the length of list
"""def lis_len(list):
    print(len(list))      #positional aurgements should not be empty in this case

cities=["mumbai","delhi","kolkata"]  
lis_len(cities)  
#write a funcition  to print item in one line
def print_li(list):
    for item in list :
        print(item,end=" ")
print_li(cities) """
#write a fn of n (n is parameter)
# write a fn for usd to inr
'''def converter(usd_val):
    inr_val=usd_val*83
    print(usd_val, "usd=", inr_val,"inr")
converter(3)   '''
'''def identi(n):
    if (n%2!=0):
        print("Odd")
    else:
        print("even")  

identi(4)        

#Recursion ==> when function calls it self repeatdly
def show(n):
    if (n==0): #base case ==> stoping part of recusion 
        return
    print(n)
    show(n-1)

show(6)   
 
# case to return n!
def fact(n):
    if (n==0 or n==1):  #base case
        return 1
    else:
        return n*fact(n-1)
    
print(fact(9))    '''
'''#write a recursive  function to calculate sum of n natural numbers
def sum_n(n):
    if(n<=0):
        return 0
    return  sum_n(n-1)+n
    
print(sum_n(9))  '''

#war function to print all elements in a list
def print_list(list, indx=0):
    if(indx==len(list)):
        return
    print(list[indx])
    print_list(list,indx+1)
fruits=["mango","apple","lichi","kiwi"] 
print_list(fruits)



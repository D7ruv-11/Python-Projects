#loops are used to repeat instruction
#while loop===>
#print from 100 to 1
"""i=100
while i>=1: #stoping condition
    print(i)
    i-= 1"""
'''#print the multiplication table of a number n
n=int(input("your number is:"))
x=1
while x<=10:
    print(x*n)
    x+=1'''
#print the following elements in the list [1, 4,9, 16,25,36,49,64,81,100]
"""square=[]
n=1
while n<=10:
    square.append(n*n)
    n+=1
    print(square)  """
'''nums=(1,4,9,16,25,36,49,64,81,100)
x=int(input("Input number from the above tupple:"))
i=0
while i< len(nums):
    if (nums[i]==x):
        print("Found @ index",i)
        break        #used to terminate the code
    else:
        print("finding...")
    i+=1    
    '''
'''i=1
while i<=10:
    if(i%2==0):
        i+=1
        continue #acts as skip 
    print (i)
    i+=1'''

# for loop ==> loop are used for  sequential treveral 
#for treversing  list tupple strings etc
# 1. for loop (used for strings ,tupple)
'''list=[1,2,3,4,5,6,7,8]
for ele in list:
    print((ele)) '''
#for-else loop
'''num=("orange")
for dh in num:
    if (dh=='g'):
        print(dh,"chr found..")
        break
    print(dh)
else :
    print("end")'''
#Range    range(start?,stop,step) #default step size is one
   #(0,5)
"""for i in range(5): #here 5 is stoping condition
    print(i)
for e in range(2,10):   #range(start,stop)
    print(e)
for z in range (2,20,2): #range(staart,stop, step)
    print(z)"""
#print odd numberrs
# for r in range(1,101,2)
 #   print(r)
#print number 1 to 100
'''for d in range(1,101):
    print(d)'''
#print number 100 to 1
'''for p in range(100,0,-1):   #step size can be negative
    print(p)'''
#print multiplation table of n
'''n=int(input("Enter the number:"))
seq= range(1,11)
for i in seq:
    print(n*i)      '''#pass satement is used for temprory hold for future code
'''n=int(input("get number:"))
sum=0
for i in range(1,n+1):
    sum+= i
print("toatal sum:",sum)    
  '''
'''#finding factoria;l
n=int(input("get number:"))
prod=1
for i in range(1,n+1):
    prod*= i
print("factorial is:",prod)    '''


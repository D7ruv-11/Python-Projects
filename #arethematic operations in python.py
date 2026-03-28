 #arethamatic operations
        #print sum
a=45
b=67
sum= a+b
       #print diff
diff=a-b
        #print product
pro= a*b
       #print div
div=a/b
       #print mod (remainder)
mod= a%b
       #print hO
hO=a**b
print(sum)
print(diff)
print(mod)
print(pro)
print (div)
print(hO)  
     #rational operations
c=67
d=78
print (c==d)
print(c>=d)
print (c!=d)
print (a>b)
print (a<b)
     #assignment operator
num=90
num=num+10      # 90+10=100
#other method of doing the same thing!
num+=10         #100+10=110
print("num:",num)
      #logical operator
print(not True)            # not operator
print(not False)
e=34
f=45
print(not (e>f))
print(not (e<f))  
                           #and operator
val1=True
val2=False
print("and operator:",val1 and val2)
                           #or operator             
val1=True     
val2=False
print("or operator:",val1 or val2)
       #Type conversion (automatic data type conversion) 
g=9
h=8.980
sum=g+h
print(type(g))  #its an int data type
print(type(h))  #its a flot data type 
'''if the sum of a float and an int is done then 
   int is automatically converted into floting value 
   since floating value will have more data so int is converted to flot'''
print("sum is:",sum)   #final answer is a floating value
       #Type casting   (manua data type conversion)
i=7
j=int("9")
sum=i+j
print(sum)
       #taking input in python
name=input("enter your name:")
print( "yah!" , name)   #whenever input is taken the end data type is always str
#EX:
val=input("enteryour age:")
print(type(val),val)
      #To take any other data type as an input we need to type cast it!
#EX:
val1=int(input("enter your age:"))    #str to int data type conservation
print(type(val1),val1)      
#EX:
val2=float(input("enter your age:"))    #str to float data type conservation
print(type(val2),val2)      
  #Q1    #WAP TO INPUT TWO NUMBERS AND PRINT THERE SUM
     # int
num1=int(input("enter your value 1:"))
num2=int(input("enter your value 2:"))
sum=num1+num2
print ("your summation is:",sum)
  #Q2   #WAP to input two numbers and  print there average!
     #float   
num3=float(input("enter your value 1:"))
num4=float(input("enter your value 2:"))
sum2=num3+num4/2
print ("your summation is:",sum2)
   #Q3     #WAP to input two numbers and get  print the area of square!
val3=int(input("side 1:"))
Area=val3**2
print("your area of square is:",Area) ''' 
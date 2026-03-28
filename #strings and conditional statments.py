       #strings and conditional statements!
str=" this is  a string ."
str="dhruv" 
  #escape sequence character (\n),(\t)
str1= "this is  a  string.\nI am Dhruv"      #(\n used to put the further semtence intonext line)
print(str1)
str2= "this is  a  string.\tI am Dhruv"     #(used to bring a tab space btwn sentence)
print(str2)
    #operation on strings
str3="Dhruv"                     #concatenation
str4="i love u"
print(str3+str4)
str5=" this is a string ."      #concatenation and length  
str6="dhruv" 
print(len(str5+str6))            #len= geting length of a str it is a fn
     #indexing =>  to access character
str7="Dhruv"
ch=str[4]
print(ch)
    #slicing => accesing part of string
  #str[starting_index:final index]  endiong index is not included
str8="This is my python journey"
print(len(str8))
print(str8[5:20])          #slicing (postive indexing)
print(str8[0:4])
str9="This is my python journey"
print(len(str8))
print(str9[-5:-2])          #slicing (negative indexing)
print(str9[-20:])
      #str.endswith() =>  end with perticular sub string!
      #str.capatlize()=> to capatlize any string
      #str.repalce(old,new)=> replace all occurence of old 
      #str.find(word)=> find the word giving its first occuring index
      #str.count()=> count the occurance of question
 #Q1  WAP TO INPUT USER FIRST NAME AND PRINT ITS LENGTH
char=(input("your name is:"))
print( "length of str is:",len(char))
  #Q2 WAP TO FIND  THE OCCERENCE OF $ IN A STRING
str90= "hi $ i am the $ symbol $99.90"
print(str90.count("$"))  
                       # conditional statement
'''age=int(input("your age is:"))
if (age>=18):
    print("can vote and apply for lisence")
elif(age<18):
    print("ja bacha hai tu abhi cycle chala")'''
light=(input("enter coloryou see:"))
 
if(light=="red"): # gap is knnown as indentation
    print("stop")
elif(light=="yellow"):
     print("watchout")
elif(light=="green"):
     (print("go"))    
else:(print(" ye kon sa trafic light hai bhai?"))
# write a programe to assign grade
marks=int(input("enter your marks:"))
 
if(marks>=90):
     print("grade=A");
elif(90>marks>=80):
     print("grade=B")
elif(80>marks>=70):
     print("grade=C")   
else:
    print("grade=D")

   #nesting
age=int(input("your age is:"))

if(age>=18):
     if(age>=60):
          print ("cannot drive")
     else:
          print("can drive") 
else:
     print("cannot drive") 
          
#Q3  WRITE A PROGRAME TO FIND IF A NNUMBER ENTERD BY YOU IS ODD OR EVEN
num=int(input("enter your number"))

if(num%2==0):
     print("Even number")
else:
     print("odd number")     

#  WAP TO FIND THE GREATEST NUMBER  AMONG GIVE NUMBER
a=int(input("Enter your number:"))
b=int(input("Enter your number:"))
c=int(input("Enter your number:"))

if (a>b)and(a>c):
     num=a
elif (b>a)  and (b>c) :
      num=b
elif (c>a) and (c>b):
     num=c
print (num)  
#WAP to  check if a number is multiple of 7 
a=int(input("Enter your number:"))
b=7
rxe=a%b
if rxe==0:
     print("yes it is a multiple of Senven")
else:
     print("no it is not a multiple of seven ")     
     
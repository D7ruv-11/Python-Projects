  ''' # lists and tupples
#list=> is built in data type that store multiple valueed
 # can store elememts of different datatype
marks=[67.7,78.9,90.8,56.9,90.7,87.6]
print(marks[2])
marks3=["Dhruv",18, "banglore"] #list can contain veriable  data type
print(marks3[0])    #string=>immuatable , list=> mutable
     #list slicing
print(marks[1:3])    
print(marks[-4:-1])
  # list Methods 
list=[2,4,6,8,10]
list.append(12)    #add the number  to the list 
list.sort(reverse=True) # This arranges it in desending order
list.remove(2)     #  delete the given number
list.pop(3)     #delete the number present at entered index in ()
list.sort()  # arrange the end order in the ascending order
list.reverse()  #reversde the enire final list
list.insert(4,2)    #list.revrse(index number, element) inserts number
print(list)
list2=["a","d","c","f","z","x"]
list2.sort()       #
print(list2)
  
  # tupples=>built in data type that lets us create immutable sequences of value
tup=(2,4,6,8,10)
print( type(tup))
print(tup[0])
#tupple does not support item assignment!
tup1=(1,)   #=> single valued tupple must be written with a "," so that it should not  miss took as the entered value as integer
#slicing in tupple
print(tup[1:3])
#methods in tupples 
tup2=(2,0,7,9,0,4)
print(tup2.index (0))  #returns the index of the first occurance
print(tup2.count(0)) #list number of times the element occurs in the given tupple
#WAP TO ASK THE USER TO INUput 3 movies names &store them in list 
movie1=(input("enter the movie name 1: "))
movie2=(input("enter  the movie namw 2:"))
movie3=(input("enter the movie name 3:"))
movies=[movie1,movie2,movie3]
print(movies)    # in this case you have created a lsit you have not stored in the  existing created list 

#  rewritten  code to correct mistake
movies=[]
movies.append(input("movie1:" ))
movies.append(input("movie1:" ))
movies.append(input("movie1:" ))
print(movies)'''
#WAP to check  if the list contains palindrome of elements
#example of palindrome ===>  afifa   
#above example say that if we read it from forward and backword gies me the same name and meaning
ot=[]
ot.append(input("Enter the character1:"))
ot.append(input("Enter the character2:"))
ot.append(input("Enter the character3:"))
ot.append(input("Enter the character4:"))
fir_copy = ot.copy()
fir_copy.reverse()
if (ot == fir_copy):
  print("this is a palindrome")
else:    
  print("this is not a palindrome")
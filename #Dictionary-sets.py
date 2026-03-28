# Dictionary ==> it is   used to store data values in key:value pairs
#they are unordered mutable and dont allow duplicate keys!
info={ 

    "key": "value",
    "age": 25 ,
    "jfjx":"yout",
    "marks":[45,56,78,90]
}
info["age"] =45  #overwritting  takes palce
print(info["age"])
null_dict={}
null_dict["name"]="DHRUV"
print(null_dict)
#nested dictionary
student={
    "name":"dhruv",
    "score":{
        "chem":78,
       "phy":90,       #here the key "score" is the nested dict
        "math":100

    }
}  
print(student)
#method in dictionary
print(len (list(student.keys()))) #here student.keys() gives all the keys and len print length
print(list(student.values())) #it returns values and list them down
print((list(student.items()))) #it gives the keys and values in form of tupple
print((student.get("name"))) #if it exist in dict the it print value otherwise it shows none
#you can also use student["name "] to print value if it exist it prints else shows error
student.update({"city":"banglore"})
print(student)
# set in python ==> collection of unodered items
collection={1,2,3,4,4,4,4,6,"hello","hello","world"} 
print(len(collection))  #it ignores duplicated data 
collect2=set() #creation of empty set
# METHODS IN SETS
name={"Dhruv",18,"banglore"}
name.add("dhruv love you man") #add the ele in set
name.remove(18) #remove the ele from  set))
name.pop() #pops out any random number from the set\
name.clear()#cleas out the entire set turn it to be na empty set
print(name)
#set union and intersection
dh={1,2,3}
un={3,4,5}
print(dh.union(un))  #set1.union(set2)  combine the set
print(dh.intersection(un))   #set1.intercetion(set1)  unique common element in the set'''
 
#wap
dictionary={
    "cat":"a samll animal",
    "table":["a piece of firnuture","a list of facts and figures"]
}
print(dictionary)
#wap
lang={"python","java","c++","javascript","java","c++","C"}
print(len(lang))
#wap  to enter  marks of 3 subjects from the user and store them in a dictionary 
#start with empty dict& addone by one
marks={}
z=int(input("enter phy marks:\n"))
marks.update({"phy": z})
x=int(input("enter phy marks:\n"))
marks.update({"maths":x})
d=int(input("enter chem marks:\n"))
marks.update({"chem":d})
print(marks)
#wap to store 9, 9.0
values={9,"9.0"}
print(values)

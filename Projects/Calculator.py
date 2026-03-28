#The below calculator is made  for basic daily life expenditure 

#Enter  all the inputs:  (rent , subscription , food & miscellaneous,electricty,charge per unit,number of person the amount should split into ) 

Rent=int(input("Enter the rent amount:"))
subs=int(input ("Enter the subscription amount:"))
food_mis=int(input("Enter the food & miscellaneous amount: "))
unit= int(input("Enter the  electric units used :"))
charge_per_unit= int(input("Enter the  charge per unit value :"))
persons=int(input("Enter the number of persons the total bill should split into:"))
electricty=unit*charge_per_unit
total_bill_per_person= Rent+subs+food_mis+electricty/persons
print(total_bill_per_person)
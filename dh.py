ot=[]
ot.append(input("Enter the character1:"))
ot.append(input("Enter the character2:"))
ot.append(input("Enter the character3:"))
ot.append(input("Enter the character4:"))
fir_copy = ot.copy()
fir_copy.reverse()
print(ot)
if (ot == fir_copy):
  print("this is a palindrome")
else:    
  print("this is not a palindrome")
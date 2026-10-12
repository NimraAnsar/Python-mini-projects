#PYTHON CALCULATOR
num_1=float(input("Enter the 1st number:"))
num_2=float(input("Enter the 2nd number:"))
operator=input("Enter any operator(+,-,*,/,%):")
sum=(num_1+num_2)
difference=(num_1-num_2)
product=(num_1*num_2)
divison=(num_1/num_2)
modulo=(num_1%num_2)
if(operator=="+"):
   print("Sum of entered numbers is:",round(sum,3))
elif(operator=="-"):
    print("Difference of entered numbers is:",round(difference,3))
elif(operator=="*"):
  print("Product of entered numbers is:",round(product,3))
elif(operator=="/"):
   print("Division of entered numbers is:",round(divison,3))
elif(operator=="%"):
    print("Modulo of entered numbers is:",round(modulo,3)) 
else:
   print("You have entered invalid operator!")       

 
#PYTHON WEIGHT CONVERTOR
weight=float(input("Enter your weight:"))
unit=str(input("Enter unit(kg/lb):"))         #lb...unit of pounds
if(unit=="kg"):
 weight=weight*2.205                          #1kg=2.205lb
 unit="lb"
 print("Your weight is:",round(weight,3),(unit))
elif(unit=="lb"):
 weight=weight/2.205
 unit="kg"
 print("Your weight is:",round(weight,3),unit)
else:
    print("Invalid unit!")   
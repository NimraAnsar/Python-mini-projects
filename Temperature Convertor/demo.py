#PYTHON TEMPERATURE CONVERTOR
Temperature=float(input("Enter Temperature:"))
unit=input("Enter unit(C/F):")
if(unit=="C"):
    temp=(round((Temperature*9)/5+32,1))
    unit="F"                                          
    print(f"Temperature is:{temp}\u00B0{unit}")
elif(unit=="F"):
    temp=round((Temperature-32)*5/9,1)
    unit="C"
    print(f"Temperature is:{temp}\u00B0{unit}")
else:
    print(unit,"is invalid  for unit!")

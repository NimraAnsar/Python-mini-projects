print("nn is my name.")
print("my age is 5")
print("nn is my name and my age is 5")
print("nnis my name.","my age is 5.")
print("nn is my name."+"my age is 5.")
print(6+6)
name="nn"
age="6"
price="45"
print(name,age,price)
salary=500
print(salary)
age="65"
height="tall"
print(age,height)
gender="m"
print(gender)
print("hello world")
height=6.7
weight=67
print(height,weight)
_israining="True"
_isstudent="False"
print(_israining,_isstudent)
_isstudent=True
_ispainting=False
a=6               #1st number
b=4               #2nd number
sum=a+b           #adding numbers
print(sum)        #printing result
"""this program calculates difference of two numbers"""
a=18
b=12
difference=a-b
print(difference)
"""this program calculates sum of three numbers"""
x=33
y=20
z=3.5
sum=(x+y+z)
print(sum)
a=22                #1st number
b=4                 #2nd number
product=a*b         #product of two numbers
print(product)      #printing result
"""this program calculates division of two numbers"""
x=55
y=13
division=x/y
print(division)
"""this program calculaes the reminder """
reminder=x%y
print(reminder)
a=16                        #1st number
b=4                         #2nd number
power=a**b                  #a to the power of b
print(power)                #print(power)
"""_this calculation shows relational/comparision data type"""
x=20
y=34
print(y<x)                #less than
print(x>y)                #greater than
print(x==y)               #equal to
print(x!=y)               #not equal to
"""this calculational shows assignment data type"""
a=12                     #1st number
a+=6                     #2nd no.(6)is being added to 1st one
print(a)                 
a=35
a-=18                  #2nd no.(18)is being subtracted from 1st one
print(a)
x=45
x*=3                   #3 is multiplied with 45
print(x)
y=67
y/=5
print(y)               #67 is divided by 5
y=67
y%=5                   #reminder 
print(y)
"""this calculation shows the use of logical operator"""
a=50
b=30
print("and operator:",(a>b)and(a==b))
x,y=13,25
print("or operator:",(x==y)or(x<y))
a,b=5,10
print("not operator:",not(a<b)or(a==b))
x,y,z=3,4,5
print("and operator:",(x==y==z)and(y>x<z)and(y<x>z))
a,b,c=5,6,7
print("or operator:",(b>a<c)or(b==c==a)or(a!=b!=c))
x,y,z=3,4,5
print("not operatot",not(x!=y!=z)or(x==y==z)or(z>x<y))
       #type conversion
a,b=21,4.5
print(a+b)  
       #type casting
x,y=15.5,9
print(int(15.5)*9)
a,b=2.65,12
print(int(2.65)+12)
a,b=2.5,16
print(float(16)-a)
m,n,o=4.67,23,6.77
print(int(m)+n+int(o))
print("hello world")
     #use of user input
name=input("enter your name:")
print("hello",name)   
num_1=int(input("enter first num:"))
print("oops!",num_1)
              #Exercise 1 Rectangle Area Calcu:
lenght=int(input("enter the lenght;",))
width=int(input("enter the width:",))
print("area=",lenght*width,"cm^2")
              #Exercise 2 Shooping Cart Program
item=input("What item would you like to buy?")  
price=float(input("What is the price?"))  
quantity=int(input("How many would you like?"))  
total=price*quantity
print(f"you have bought{quantity}x{item}/s")
print(f"your total is:{total}")
print("hello to new world")
                         
#strings 
variable=("free")
print(len(variable))      #length of variable
enter=("time")
print(len(enter))
print(len(variable+""+enter))
file="poetry"            #indexing
print(file[2])             
random="inverter"
print(random[5])
way="apnacollege"        #slicing
print(way[1:4])
str="slicing"
print(str[0:5])
print(str[ :3])
print(str[2:])
print(str[-3:-1])
stem=("i am learing python")       #.endswith()function use
print(stem.endswith("er"))
print(stem.endswith("hon"))
print(stem.capitalize())            #.capitalize()function use
free=("i am python begenier")
print(free.capitalize())
logic=("i am learing python from Source A")
print(logic.replace("o","a"))             #.replace(old:new)
print(logic.replace("python","javascript"))
variable=("i am python beginner")
print(variable.find("t"))                  #.find("")
print(variable.find("am"))
print(variable.find("c"))
print(variable.count("o"))                  #.count("")
print(variable.count("c"))
#write aprogram to input user's first name & print its lenghth
name=input("enter your name:")
print("length of your name is :",len(name))
#write aprogram to find the occurance of "S"in a string
file="hey i am $ symbol"
print(file.count("$"))
                #conditional statements
light="red"   
if(light == "red"):      
    print("stop!")       
light="green"
if(light=="red"):
    print("stop!")    
elif(light=="yellow"):
    print("wait...")
elif(light=="green"):
    print("Go!")    
light="pink"
if(light=="yellow"):
    print("WAIT")
elif(light=="red"):
    print("stop") 
elif(light=="green"):
    print("GO!")
else:
     print("error in system") 

#write a program to check even/odd number given by user
number=int(input("enter any number(even/odd):"))   
vem=number%2
if(vem==0):
    print("you entered an even number!")  
else:
    print("you entered an odd number!")  

#write a program to find the greatest of 3 numbers entered by user  
num_1=int(input("enter the 1st number:"))
num_2=int(input("enter the 2nd number:"))                              
num_3=int(input("enter the 3rd number:"))      
if(num_1>num_2 and num_1>num_3):  
    print("num_1 is greatest")   
elif(num_2>num_3):
    print("num_2 is greatest")      
else:
    print("num_3 is greatest")       
print(type("and"))
#write a program to find if a number is multiple of 7 or not
num=int(input("enter the number:"))
rem=(num%7)
if(rem==0):
    print("is multiple of 7")
else:
    print("is NOT a multiple of 7")    

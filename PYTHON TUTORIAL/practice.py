#list and their functions
A=[1,2,3,4,5]
(A.append(9))              #.append()
print(A)
(A.append(6))
print(A)
B=[9,4,6,2,5]             
(B.sort())                #.sort()
print(B)
(B.sort(reverse=True))    #.sort(reverse=True)
print(B)
(B.reverse())             #.reverse()
print(B)
C=[5,11,7,0,8,3]
(C.insert(3,2))           #.insert()
print(C)
(C.remove(3))            #.remove()
print(C)  
ver=[4,5,9,5,8]
(ver.remove(5))
print(ver)
(ver.pop(2))
print(ver)
#Write a program to ask the user to enter names of their 3 favorite movies & store them in a list
                           #Enter your 3 favourite movies
A=input("Enter your 1st favorite movie:")
B=input("Enter your 2nd favorite movie:")
C=input("Enter your 3rd favorite movie:")
Dice=[A,B,C]
print(Dice)
print(type(Dice))
#if a list is palindrom or not
X=[6,4,8,3,9]
Y=X.copy()
Z=Y.reverse()
if(X==Z):
   print('palindrom')
else:
   print("not palindrom")
   #WAP to count the no. of students with "A" grade in the following tuple
   #("C","D","A","A","B","B","A')
   qwer=("C,D,A,A,B,B,A")
   rto=(qwer.count('A'))
   print(rto)
   #store the above value in a list and sort them from "A" to "Z"
   mal=["C","D","A","A","B","B","A"]
   mal.sort()
   print(mal)
                            #Dictionary and sets
   #Store words in a dictionary 
   Mon={
      "Cat":"a small animal",
       "Table":["a piece of furniture,facts and figure"]
   }  
   print(Mon)
   #You are given a list of subjects for students.Assume 1 classroom is required for
   #1 sub.how mant classroom are needed by all students.

   dict={
     "python","java","c++","javascript","python","c++","python","java","c","java"
   }
   print(len(dict))
   #WAP to enter marks of 3 sub from the user and store them in dictionary.start with empty dict &add items one by one
   A=input("Enter the name of 1st sub:")
   B=input("Enter the name of 2nd sub:")
   C=input("Enter the name of 3rd sub:")
   X=int(input("Enter the marks of 1st sub:"))
   Y=int(input("Enter the marks of 2nd sub:"))
   Z=int(input("Enter the marks of 3rd sub:"))
   Vem={
   }
   Vem.update({A:X,B:Y,C:Z})
   print(Vem)     
   #Find a way to store 9& 9.0 as seprate values in a set.      
   xampa={9,"9.0"}                #1st methord....write 1 value as string
   print(xampa)
   alpha=[("int",9),("float",9.0)]       #2nd methord.....mention their data types
   print(alpha)
                        #LOOPS
   xyz=1
   while xyz <= 100:                      #print numbers from 1 to 100
      print(xyz)
      xyz+=1
   abc=100
   while abc>=1:                         #print numbers from 100 to 1       
      print(abc)
      abc-=1

   xo=(4)                          #make a multiplication table of number "n"
   xa=(1)
   while xa<=10:
      print(xo*xa)
      xa+=1

   tup=(1,4,9,16,25,36,49,64,81,100)                   #search for a number "n" in this tupel using loop   
   user=int(input("Enter a number from given tupel:"))      
   index=0
   while index < len(tup):
      if(tup[index]==user):
         print((user),("found"))
      index += 1
##for loop      
   a=(1,4,9,16,25,36,49,64,81,100)
   for val in a:
      if(val==36):
         print(36,"found")
   #print no.s fromm 1 to 100 and 100 to 1 using for loop and range
   for nul in range(1,101):
      print(nul)
   for kl in range(100,0):
      print(kl)
   #print multiplication table for a no. "n"
   for cal in range(6,66,6):
      print(cal)
   #WAP to find the sum of first "n" numbers(natural no.s)using while loop
   num=1
sum=0
while (num<=7):
    sum+=num
    num+=1
print(sum) 
#by using for loop
n=7
mus=0
for i in range(1,n+1,1):
   mus+=i
   print(mus)

#WAP to find factorial of first "n"numbers(using for)
nmb=6
multi=1
for l in  range (1,7,1):
  multi*=l
print(multi)
#while loop
nnm=5
lk=1
prod=1
while (lk<=nnm):
  prod*=lk
  lk+=1
print(prod)  
                #FUNCTIONS & RECURSION
#Average of n numbers
n=3,4,5
def cal_vvup(a,b,c):
    sum=(a+b+c)
    avg=(sum)/3
    return(avg)    

lii=cal_vvup(3,4,5)
print(lii)

#WAP to print length of a 2 lists.(list is the parameter)
aabb=["tables","chairs","lamps","machines","dryer"]
cites=["lahore","karachi","multan"]
def cal_vvup(list):
    print(len(list))

cal_vvup(aabb)
cal_vvup(cites)  
#WAF to print elements of list in a single line (listis the parametter)
lisst=[3,77.67,45,21,20,67,44,78,35,22]
hulk=["lock","key","bullet","sticker","stamp"]
print(lisst,end="")
print(hulk)

#WAF to write a factorial of n.(n is the parameter)
nn=5
def fed_mm(mn):
   pprod=1
   for p in range(1,nn+1,1):     
       pprod*=p
   print(pprod)

fed_mm(5)
#WAF to convert USD(ammerican doollar) in to IND(indian rupee) 

def cal_hiam(usd):
    ssyd=usd*83
    print(ssyd)

cal_hiam(6)
#WAF to tell if a number  "n" is even or odd

def cal_bll(a):
   bkk=a%2
   if(bkk==0):
    print("EVEN")
   else:
      print("ODD")  

cal_bll(100)    
                     #RECURSION
#WA recurcsive function to write 1st "n" natural numbers
def cal_bbb(n):
    if(n==0):
        return 
    print(n)
    cal_bbb(n-1)
cal_bbb(4)
#WA recurcsive function to write the sum of  1st "n" natural numbers
def smn(q):
    if(q==0):
        return 0
    return smn(q-1)+ q

print(smn(8))    
#WA recursive program to calculate the factorial of n number
def cal_art(h):
    if(h==0 or h==1):
        return 1
    return cal_art(h-1)*h
print(cal_art(7))                     
   
#WA recursive function to print all elements in a list
 




               #OOPS
#Create student class that takes name of student & marks of 3 subj as argument in 
#constructor .Then creates a method to print average.
class Student:
    def __init__(self,sub_name,sub_marks):
         self.fullname=sub_name
         self.fullmarks=sub_marks
    def average(self):
            sum=0
            for val in self.fullmarks:          
             sum+=val
            avg=sum/3
            print("Hi Dear:",self.fullname,"Your averge score is:",avg)
            
            print(sum)

s1=Student("Maha",[66,87,33])
print(s1.fullmarks)
s1.average()

#"Create account class with 2 attributes --balance & account no,
#Create methods for debit,credit & printing the balance."
class Account:
     def __init__(self, balance,account_no):
          self.balance=balance
          self.account_no=account_no

     def debit(self,amount):
          self.balance =- amount
          print(amount, "is debited")
          print("now total balance is","")

     def credit(self,amount):
                  self.balance =- amount
                  print(amount, "is credited")
                  print("now total balance is","")

     def total (self):
                  print(self.balance)

acc1=Account(20,000,"abd5656")
print(acc1.balance)
print(acc1.account_no)        

#"Define a CIRCLE class to create a circle with radius r using constructor.
#Define an Area() method of class which calculates area of circle.
#Define Perimeter()of class which calculates perimeter  of circle."
class Circle:
       def __init__(self,radius):
              self.radius=radius
       def Area(self):
              print(3.14*self.radius**2)
       def Perimeter(self):
              print(2*3.14*self.radius)

cc=Circle(4)
print(cc.Area) 
print(cc.Perimeter)

#Define a EMPLOYEE class with attributes role,department&salary.
#This class also has a showDetails()method.Create a Engineer class that inherits properties 
#from Employee&   attributes:name&age.
class Employee:
       def __init__(self,role,department,salary):
             self.role=role
             self.department=department
             self.salary=salary

       def showDetails(self):
             print("role:",self.role)
             print("department:",self.department)
             print("salary:",self.salary)

#emp_1=Employee("accountant","Finance",""60,000")  #when Engineer class built,remove  this object.
#emp_1.showDetails()

class Engineer(Employee):
     def __init__(self,name,age):
      self.name=name
      self.age=age
     super.__init__("Engineer","IT",75000)

eng_1=Engineer("asher","23")
eng_1.showDetails()
 # print(self.name) 
 # print(self.age)  

#"Create a calss called ORDER which stores item & its price
#Use Dunder function __gt__(means greater than) to convey that: order1 > order2 if 
#price of order1 > price of order2."
class Order:
      def __init__(self,item,price):
            self.item=item
            self.price=price
      def __gt__(self,order_2):
            return self.price>order_2.price   


order_1=Order("chips","23")
order_2=Order("nuts","15")
print(order_1 > order_2)





   
   
#COMPOUND INTEREST CALCULATOR
principle=0
while principle <= 0:
    principle=int(input("Enter the principle amount:"))
    if(principle<=0):
        print("Principle cannot be less than or equal to zero.")
rate=0
while rate<=0:
    rate=int(input("Enter the interest rate:"))
if(rate<=0):
    print("Rate cannot be less than or equal to zero.")
time=0
while time<=0:
    time=int(input("Enter time in years:"))
if(time<=0):
    print("Time cannot be less than or equal to zero.")
total_balance=(principle*pow(1+rate/100,time))            
print(f"Your total balance after {time} year/s is:${total_balance:.2f}" )

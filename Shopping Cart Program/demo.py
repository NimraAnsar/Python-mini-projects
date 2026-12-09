#PYTHON SHOPING CARAT PROGRAM
foods=[]
prices=[]
total=0
while True:
    food=input("Enter the food_item(press q to quiet):")
    if(food.lower()=="q"):
        break
    else:
        price=float(input("Enter the price:"))
        foods.append(food)
        prices.append(price)
print("*----YOUR CARAT----*")
for val in foods:
    print(val,end=" ")
    print()
for mn in prices:  
 total += price
print(f"Your total bill is:RS {total}/-")
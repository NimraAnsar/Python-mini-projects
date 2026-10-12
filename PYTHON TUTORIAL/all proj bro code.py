#PYTHON WEIGHT CONVERTOR
#weight=float(input("Enter your weight:"))
#unit=str(input("Enter unit(kg/lb):"))         #lb...unit of pounds
#if(unit=="kg"):
# weight=weight*2.205                          #1kg=2.205lb
# unit="lb"
# print("Your weight is:",round(weight,3),(unit))
#elif(unit=="lb"):
# weight=weight/2.205
 #unit="kg"
 #print("Your weight is:",round(weight,3),unit)
#else:
#    print("Invalid unit!")        

#PYTHON TEMPERATURE CONVERTOR
#Temperature=float(input("Enter Temperature:"))
#unit=input("Enter unit(C/F):")
#if(unit=="C"):
 #   temp=(round((Temperature*9)/5+32,1))
 #   unit="F"                                          
 #   print(f"Temperature is:{temp}\u00B0{unit}")
#elif(unit=="F"):
 #   temp=round((Temperature-32)*5/9,1)
 #   unit="C"
 #   print(f"Temperature is:{temp}\u00B0{unit}")
#else:
 #   print(unit,"is invalid  for unit!")

#E-MAIL SLICER PROGRAM
#e_mail=input("Enter the e-mail:")     #nimra123@gmail.com
#index=e_mail.index("@")
#username=e_mail[:index]
#domain=e_mail[index+1:]
#print(f"Your Username is: {username}and Domain is: {domain}")

#COMPOUND INTEREST CALCULATOR
#principle=0
#while principle <= 0:
 #   principle=int(input("Enter the principle amount:"))
 #   if(principle<=0):
  #      print("Principle cannot be less than or equal to zero.")
#rate=0
#while rate<=0:
 #   rate=int(input("Enter the interest rate:"))
#if(rate<=0):
 #   print("Rate cannot be less than or equal to zero.")
#time=0
#while time<=0:
 #   time=int(input("Enter time in years:"))
#if(time<=0):
#    print("Time cannot be less than or equal to zero.")
#total_balance=(principle*pow(1+rate/100,time))            
#print(f"Your total balance after {time} year/s is:${total_balance:.2f}" )

#PYTHON COUNTDOWN TIMER
#import time
#my_time=int(input("Enter the time in seconds:"))
#for val in range (my_time,0,-1):
 #sec=val % 60
 #min=int((val /60)%60)
 #hour=int((val /3600))
 #print(f"{hour:02}:{min:02}:{sec:02}")
 #time.sleep(1)
#print("TIME UP!")

#PYTHON SHOPING CARAT PROGRAM
#foods=[]
#prices=[]
#total=0
#while True:
 #   food=input("Enter the food_item(press q to quiet):")
 #   if(food.lower()=="q"):
  #      break
  #  else:
#        price=float(input("Enter the price:"))
#       foods.append(food)
#        prices.append(price)
#print("*----YOUR CARAT----*")
#for val in foods:
#    print(val,end=" ")
#    print()
#for mn in prices:  
# total += price
#print(f"Your total bill is:RS {total}/-")

#PYTHON QUIZ GAME
questions=("Q1:What is the name of national animal of Pakistan?",
          "Q2:What is the name hottest planet in solar system?",
          "Q3:At whar temperature water starts boiling?",
          "Q4:How many bones are in human body?",
          "Q5:Which colour absorbs sunlight most?")
options=(("A.Goat", "B.Tiger" ,"C.Markhore", "D.Deer "),
        ("A.Venus", "B.Mercury", "C.Pluto",  "D.Earth"),
        ("A.89C",  "B.106C",  "C.90C",  "D.100C" ),
        ("A.206",  "B.205",  "C.209",  "D. 200 "),
        ("A.White",  "B.Red",  "C.Black",  "D.Purple"))

#score=0
#guesses=[]
#answers=("C","B","D","A","C")
#question_num=0
#for val in questions:
 #   print("---------------------------------")
#    print(val)
   
 #   for kal in options[question_num]:
#print(kal)
#    guess=(input("Enter your answer(A,B,C,D):")).upper()
#    guesses.append(guess)
#    if(guess==answers[question_num]):
#     print("CORRECT!")
#     score+=1
#    else:
#     print("INCORRECT!")
#     print(f"Correct answer is {answers[question_num]}")
#    question_num +=1
#print("-------------------")
#print("      *RESULT*           ")
#print("-------------------")

#print("answers:" , end="")
#for mn in answers:
#   print(mn, end="")
#print()
#print("gussess:" , end="")
#for nim in guesses:
#   print(nim, end="")
#print()
#result=int(((score)/len(questions))*100)
#print(f"YOUR RESULT IS:{result}%")

#PYTHON  CONCESSION STAND
#menu={
 # "PIZZA":3.0,
 #  "NACHOS":4.50,
 # "POPCORN":6.00,
 # "FRIES":2.50,
 # "CHIPS":1.00,
 # "SODA":3.00,
 # "LEMONADE":4.25,
#}
#total=0

#print("------------------------------")
#print(       "*******MENU*******"       )
#for key,value in menu.items():
 #   print (f"{key:10}: ${value:.2f}")
#cart=[]
#while True:
#    item=input("Enter your item(press Q to quit):").upper()
#    if (item)=="Q":
#        break
 #   elif menu.get(item) is not None:
 #      cart.append(item)

#print("--------------------------------------")
#print("-------*YOUR ORDER*-------")
# val  in cart:
#    print(val)
# for ik  in cart:
 #   total += menu.get(ik)
#print(f"Your Total is:{total:.2f}")

#PYTHON NUMBER GUESSING GAME
#import random
#lowest_no=1
#highest_no=100
#answer=random.randint(lowest_no,highest_no)
#is_running=True
#guesses=0
#print("WELCOME! TO THE PYTHON RANDOM NUMBER GUESSING GAME.")
#print(f"Please choose a number between {lowest_no} and {highest_no}")
#while is_running:
 #   guess=input("Enter your Guess:")
 #   if(guess.isdigit()):
 #       guess=int(guess)
 #       guesses+=1
 #       if(guess < lowest_no or guess > highest_no):
 #           print("That number is out of range")
 #           print(f"Please choose a number between {lowest_no} and {highest_no}")
 #       elif(guess < answer):
   #         print("Too Low!Try again")
   #     elif(guess > answer):
   #         print("Too High!Try again")
#else:
  #          print(f"CORRECT!.The answer was {answer}")
  #          print(f"Total number of guesses:{guesses}")
  #          is_running=False
  #  else:  
  #      print("INVALID GUESS")
  #      print(f"Please choose a number between {lowest_no} and {highest_no}")

#ROCK PAPER SCISSORS
#import random
#options=("rock","paper","scissors")
#running=True
#while running:
#    player=None
#    computer=random.choice(options)

    #while player not in options:
     # player=input("Enter your option(rock,paper,scissors):")
#      print(f"player:{player}")
#      print(f"computer:{computer}")
#      if player==computer:
#        print("its tie!")
#      elif player=="rock" and computer=="scissors":
#        print("You Win!")
#      elif player=="paper" and computer=="rock":    
#        print("You Win!")
 #     elif player=="scissors" and computer=="paper":
#        print("You Win!")
#      else:
#        print("You lose!")    
#      play_again=input("Play again? (y/n):").lower()
#      if not play_again =="y":
#        running=False
#print("Thanks for Playing!")        

#DICE ROLLER PROGRAM
#print("\u25CF \u250C \u2500  \u2510  \u2502  \u2514  \u2518")
#    ● ┌ ─  ┐  │  └  ┘
#import random
#"┌─────────┐"
#"│         │"
#"│         │"
#"│         │"
#"└─────────┘"
dice_art={ 
           1:("┌─────────┐"
              "│         │"
              "│    ●    │"
              "│         │"
              "└─────────┘"),
           2:("┌─────────┐"
              "│  ●      │"
              "│         │"
              "│       ● │"
              "└─────────┘"),
           3:("┌─────────┐"
              "│  ●      │"
              "│    ●    │"
              "│       ● │"
              "└─────────┘"),
           4:("┌─────────┐"
              "│  ●    ● │"
              "│         │"
              "│  ●    ● │"
              "└─────────┘"),
           5:("┌─────────┐"
              "│ ●    ●  │"
              "│    ●    │"
              "│ ●     ● │"
              "└─────────┘"),
           6:("┌─────────┐"
              "│ ●    ●  │"
              "│ ●    ●  │"
              "│ ●    ●  │"
              "└─────────┘")
}
#dice=[]
#total=0
#num_dice=int(input("How many dice?:"))
#for die in range(num_dice):
#      dice.append(random.randint(1,6))      
#for line in range(5):
 #   for die in dice:
 #    print(dice_art.get(die)[line], end="") 
 #   print()
#for die  in dice:
#total += die
#print(f"Total:{total}")

#PYTHON ENCRYPTION PROGRAM
import random
import string

chars=" "+string.punctuation + string.digits + string.ascii_letters
chars=list(chars)
key=chars.copy()

random.shuffle(key)
#ENCRYPT
#plain_text=input("Enter a message to encrypt:")
cipher_text=""
#for letter in plain_text:
#      index=chars.index(letter)
#      cipher_text+=key[index]    
#print(f"Orignal message:{plain_text}") 
#print(f"Encrypted message:{cipher_text}")         
#DECRYPTION
#cipher_text=input("Enter a message to dencrypt:")
plain_text_text=""
#for letter in cipher_text:
 #     index=key.index(letter)
 #     plain_text+=chars[index]    
#print(f"Orignal message:{cipher_text}") 
#print(f"Encrypted message:{plain_text}")      


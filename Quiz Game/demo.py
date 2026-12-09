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

score=0
guesses=[]
answers=("C","B","D","A","C")
question_num=0
for val in questions:
    print("---------------------------------")
    print(val)
   
    for kal in options[question_num]:
     print(kal)
    guess=(input("Enter your answer(A,B,C,D):")).upper()
    guesses.append(guess)
    if(guess==answers[question_num]):
     print("CORRECT!")
     score+=1
    else:
     print("INCORRECT!")
     print(f"Correct answer is {answers[question_num]}")
    question_num +=1
print("-------------------")
print("      *RESULT*           ")
print("-------------------")

print("answers:" , end="")
for mn in answers:
   print(mn, end="")
print()
print("gussess:" , end="")
for nim in guesses:
   print(nim, end="")
print()
result=int(((score)/len(questions))*100)
print(f"YOUR RESULT IS:{result}%")

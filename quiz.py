questions = ("How many days are there in a year",
             "How many bones are there in human body",
             "what's the biggest planet in our solar system",
             "what is metamorpohis")
options =(("A.100", "B.200", "C.365", "D.400"),
          ("A.206", "B.200", "C.303", "D.0"),
          ("A.Saturn", "B.Mercury", "C.Pluto", "D.Jupiter"),
          ("A.change", "B.nothing", "C.growth", "D.illusion"))
answers =("C","A","D","A")
score=0
question_num = 0
gusses = []

 
for question in questions:
    print(question)
    for option in options[question_num]:
        print(option)
    guess =  input("enter your choice (A, B, C, D): ").upper()
    gusses.append(guess)
    if guess ==  answers[question_num]:
        print()
        print(" -----> Congratulations, you're right!")
        score += 1  
    else:
     print()
     print("------> Better Luck next time")       
    question_num += 1    
    print()

score = int(score / len(question) * 100)

print("Gusses", end=" ")
for guess in gusses:
   print(guess, end=" ")
print()
print("Answers are", end=" ")
for answer in answers:
   print(answer, end=" ")


print()

print('.'*30)
print(f"your score is <-------- {score}%  ---------->")

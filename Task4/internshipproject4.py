#initialize correct answers
correct_answer = "accra"
correct_answer1 = "africa"
correct_answer2 = "mexico"

#ask question
print("1. What is the capital city of Ghana?")
#ask user to enter correct answer
guess = input(">>>").strip().lower()
#initialize score
score = 0
#make decision when the user guess right
if guess == correct_answer:
    score += 1
    print("congratulations")
    print(f"Score: {score}")
#make decision when the user guess wrong
else:
    print("wrong answer.try again")
    score += 0
    print(f"Score:{score}")
 #ask second question
print("2.What is the second largest continent?")
#ask user to enter correct answer
guess1 = input(">>>")
#make decision when the user guess right
if guess1 == correct_answer1:
    print("congratulations!")
    score += 1
    print(f"score: {score} ")
# make decision when the user guess wrong
else:
    print("wrong answer.try again")
    score += 0
    print(f"score: {score}")
#ask third question
print("3.The 2026 FIFA World cup will be hosted by USA,Canada and...")
#ask user for input
guess2 = input(">>>")
#make decision when the user guess right
if guess2 == correct_answer2:
    print("congratulations!")
    score += 1
    print(f"score: {score} ")
#make decision when the user guess wrong
else:
    print("wrong answer.try again")
    #add nothing to the score when the user guess is wrong
    score += 0
    #print the score
    print(f"score: {score}")

import random
round_no=1
my_score=0
comp_score=0
tie=0
print("Welcome to the rock,paper,scissors game")
while round_no<=10:
    print()
    print(f"ROUND NUMBER: {round_no}")
    print("1. Rock\n2. Paper\n3. Scissors\n")
    my_choice=int(input("Pelase enter your choice(1-3): "))
    comp_choice=random.randint(1,3)
    print(f"Your choice-{my_choice}, COmputers choice-{comp_choice}")
    if my_choice==comp_choice:
        tie+=1
        print("It's a tie")
    elif my_choice==1 and comp_choice==3:
        my_score+=1
        print("You scored a point")
    elif my_choice==2 and comp_choice==1:
        my_score+=1
        print("You scored a point")
    elif my_choice==3 and comp_choice==2:
        my_score+=1
        print("You scored a point")
    elif comp_choice==1 and my_choice==3:
        comp_score+=1
        print("Computer scored a point")
    elif comp_choice==2 and my_choice==1:
        comp_score+=1
        print("Computer scored a point")
    elif comp_choice==3 and my_choice==2:
        comp_score+=1
        print("Computer scored a point")
    print(f"Your score is-{my_score}")
    print(f"Computer's score is-{comp_score}")
    print(f"Tie score is-{tie}")
    round_no+=1
print()
if my_score > comp_score:
    print("Congratulations you won the game!")
elif my_score < comp_score:
    print("Computer won the game better luck next time")
else:
    print("It's a tie!")

import time, random
from colorama import Fore, init

init(autoreset=True)

def calculator():
    num = int(input("Enter your first number: "))
    second_num = int(input("Enter your second number: "))
    print(num + second_num)

def award_ceremony():
     competitors = {1: "Donny", 2: "Belle", 3: "Louie", 4: "Millie", 5: "Louise" }
     for key, value in competitors.items():
         print(f'{key}: {value}')

     winner = int(input("Who is the winner of my heart? "))
     print("And the winner is .... ")
     time.sleep(3)
     print(f'{competitors[winner]}!')
     print("Congrats!")

def guessing_game():
    score = 0
    random_number = random.randint(a=0, b=10)
    last_number = 10
    while True:
        print(f'{Fore.BLUE}GUESS THE NUMBER! ', f'score: {score}')
        guess = int(input("What's the number? "))
        if guess == random_number:
            print(Fore.GREEN + "Correct!\n")
            score += 1
            last_number += 5
            random_number = random.randint(0, last_number)
            continue

        else:
            print(Fore.RED + "Wrong!\n")
            continue


def guessing_color():
    score = 0
    color = 'blue'
    while True:
        print(f'{Fore.BLUE}GUESS THE COLOR! ', f'score: {score}')
        guess = input("What's the color? ")
        if guess == color:
            print(Fore.GREEN + "Correct!\n")
            score +=1
            continue

        else:
            print(Fore.RED + "Wrong!\n")
            continue



guessing_color()











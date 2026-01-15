import random

def get_guess():

    try:
        guess =input("ENTER YOUR GUESS :")
        guess =int(guess)
    except ValueError:
        print("Invalid number")
        return None
    if guess > 100 :
        print("GUESS WITHIN 100")
        return None
    elif guess < 1 :
        print("GUESS WITH NEGATIVE NUMBER NOT ALLOWED")
        return None
    return guess

def play_game():
    number = random.randint(1,100)
    max_attempt = 7
    while max_attempt > 0:
        guess =get_guess()
        if guess is None:
            continue
        elif guess == number:
            print("YOU WON")
            print(f"NUMBER WAS {number}")
            print(f"REMAINING MAX ATTEMPTS {max_attempt} ")
            break
        elif guess > number:
            print("GUESS HIGH")
            max_attempt -= 1
            if max_attempt == 0:
                print("MAX ATTEMPT IS OVER")
                print(f"CORRECT NUMBER WAS {number}")
                break
            print(f"REMAINING MAX ATTEMPTS {max_attempt} ")
        elif guess < number:
            print("GUESS LOW")
            max_attempt -= 1
            if max_attempt == 0:
                print("MAX ATTEMPT IS OVER")
                print(f"CORRECT NUMBER WAS {number}")
                break
            print(f"REMAINING MAX ATTEMPTS {max_attempt} ")

is_running = True
while is_running:
    play_game()
    choice = input("do you want to continue? (y/n)")
    if choice == "y":
        continue
    elif choice == "n":
        is_running = False
    else:
        print("invalid input")






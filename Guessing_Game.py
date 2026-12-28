import random 

def play_game():
    lucky_num = random.randint(1,50)

    while True:
        user_num = int(input("Guess the magic"))

        if lucky_num == user_num:
            print("Congratulations. You won the GAME CUTIE")
            break
        elif user_num>lucky_num:
            print("TOO HIGH")
        else:
            print("TOO LOW")

            print("THANK YOU CUTIE.")

            
play_game()


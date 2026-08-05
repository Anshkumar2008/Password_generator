import random
import os
import time

HIGH_SCORE_FILE = "highscore.txt"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def loading():
    print("\nLoading Game", end="")
    for _ in range(5):
        print(".", end="", flush=True)
        time.sleep(0.3)
    print("\n")


def read_high_score():
    if not os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "w") as file:
            file.write("0")

    try:
        with open(HIGH_SCORE_FILE, "r") as file:
            score = file.read().strip()
            return int(score) if score else 0
    except:
        return 0


def save_high_score(score):
    current = read_high_score()

    if score > current:
        with open(HIGH_SCORE_FILE, "w") as file:
            file.write(str(score))

        print("\n🏆 New High Score:", score)

    else:
        print("\nCurrent High Score:", current)


def choose_difficulty():

    print("========= Difficulty =========")
    print("1. Easy (1-50)      Attempts: 10")
    print("2. Medium (1-100)   Attempts: 7")
    print("3. Hard (1-200)     Attempts: 5")

    while True:

        choice = input("\nChoose (1-3): ")

        if choice == "1":
            return 50, 10, "Easy"

        elif choice == "2":
            return 100, 7, "Medium"

        elif choice == "3":
            return 200, 5, "Hard"

        else:
            print("Invalid Choice!")


def calculate_score(attempts_left, max_attempts):

    return attempts_left * 10 + max_attempts * 5



def play_game():

    limit, max_attempts, level = choose_difficulty()

    number = random.randint(1, limit)

    attempts = max_attempts

    print(f"\nDifficulty : {level}")
    print(f"Guess a number between 1 and {limit}")


    while attempts > 0:

        print(f"\nAttempts Left: {attempts}")

        try:
            guess = int(input("Enter Guess: "))

        except ValueError:
            print("Enter numbers only.")
            continue


        if guess < 1 or guess > limit:
            print("Number out of range.")
            continue


        if guess == number:

            print("\n🎉 Congratulations!")
            print("Correct Number:", number)

            score = calculate_score(attempts - 1, max_attempts)

            print("Your Score:", score)

            save_high_score(score)

            return True, score


        elif guess < number:

            print("⬆ Too Low!")


        else:

            print("⬇ Too High!")


        attempts -= 1


    print("\n😢 Game Over!")
    print("Correct Number was:", number)

    return False, 0



def show_rules():

    print("""
========== GAME RULES ==========

1. Computer ek random number choose karega.
2. Aapko us number ko guess karna hai.
3. Har wrong guess par attempts kam honge.
4. Too Low means number chhota hai.
5. Too High means number bada hai.
6. Kam attempts me guess karne par zyada score milega.

================================
""")



def show_high_score():

    score = read_high_score()

    print("\n🏆 Highest Score:", score)



def game_menu():

    total_score = 0


    while True:

        clear()

        print("""
=================================
     🎯 NUMBER GUESSING GAME
=================================

1. Start Game
2. Game Rules
3. View High Score
4. Exit

=================================
""")


        choice = input("Enter your choice: ")


        if choice == "1":

            clear()

            loading()

            win, score = play_game()


            if win:
                total_score += score


            again = input("\nPlay Again? (y/n): ")


            if again.lower() != "y":
                break



        elif choice == "2":

            clear()

            show_rules()

            input("\nPress Enter to continue...")



        elif choice == "3":

            clear()

            show_high_score()

            input("\nPress Enter to continue...")



        elif choice == "4":

            print("\nThanks for playing! 🎮")
            print("Your Session Score:", total_score)

            break



        else:

            print("Invalid Choice!")

            time.sleep(1)



def developer_info():

    print("""
===============================
      🎮 NUMBER GUESSING GAME

      Created in Python

      Concepts Used:
      ✔ Functions
      ✔ Loops
      ✔ Conditions
      ✔ Random Module
      ✔ File Handling

===============================
""")



# Main Program

if __name__ == "__main__":

    clear()

    developer_info()

    print("""
=================================
     🎯 WELCOME TO THE GAME
=================================
""")

    time.sleep(1)

    game_menu()

    print("\n👋 Goodbye! See you again!")
import random

word = ("apple", "table", "chair", "water", "flower", "happy", "plant", "heart", "music", "light")

hangman = {
    0: (" ",
        " ",
        " "),
    1: (" o ",
        " ",
        " "),
    2: (" o ",
        " | ",
        " "),
    3: (" o ",
        "/| ",
        " "),
    4: (" o ",
        "/|\\ ",
        " "),
    5: (" o ",
        "/|\\ ",
        "/ "),
    6: (" o ",
        "/|\\ ",
        "/ \\")}

def display_hangman(wrong_ans):
    print("-----------------")
    for i in hangman[wrong_ans]:
        print(i)
    print("-----------------")

def display_answer(answer):
    print(" ".join(answer))

def display_hint(hint):
    print(" ".join(hint))

def main():
    answer = random.choice(word)
    hint = ["_"] * len(answer)
    wrong_ans = 0
    guess_letter = set()
    max_wrong_ans = 6  # Maximum wrong attempts allowed
    game_start = True

    while game_start:
        display_hangman(wrong_ans)
        display_hint(hint)
        guess = input("Enter one alphabet at a time: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("INVALID INPUT")
            continue
        
        if guess in guess_letter:
            print(f"{guess} is already guessed. Please enter a different letter.")
            continue

        guess_letter.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            wrong_ans += 1

        if "_" not in hint:
            display_hangman(wrong_ans)
            display_answer(answer)
            print("*******YOU WIN*******")
            game_start = False

        elif wrong_ans >= max_wrong_ans:
            display_hangman(wrong_ans)
            display_answer(answer)
            print("*******YOU LOSE*******")
            game_start = False

if __name__ == "__main__":
    main()

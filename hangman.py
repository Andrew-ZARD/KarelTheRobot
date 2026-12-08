"""
File: hangman.py
Name:
-----------------------------
This program plays hangman game.
Users see a dashed word, trying to
correctly figure the un-dashed word out
by inputting one character each round.
If the user input is correct, show the
updated word on console. Players have N_TURNS
chances to try and win this game.
"""


import random


# This constant controls the number of guess the player has.
N_TURNS = 7


def main():
    """
    TODO:
    """
    times = 0
    answer = random_word() #每次叫random word結果會變先把每次答案固定
    print(answer)#測試用
    dashed = ""# 給玩家看到的
    for i in range(len(answer)):
        dashed += "-"#第一局玩家只能看到dash

    while True:
        if times < N_TURNS:#玩家有七次機會
            print("The word looks like: "+str(dashed))
            print("You have "+str(N_TURNS-times)+" wrong guesses left.")

            while True:#輸入錯誤型態要一直重新輸入
                guess_alpha = input("Your guess: ").upper()
                if len(guess_alpha) != 1 or guess_alpha.isalpha() == False:
                    print("Illegal format.")
                else:
                    break

            if guess_alpha in answer:

                new_dashed = ""#蒐集猜中的部分
                for i in range(len(answer)):#處理猜中的
                    if guess_alpha == answer[i]:
                        new_dashed += answer[i]
                    else:
                        new_dashed += dashed[i]
                dashed = new_dashed
                print("You are correct!")
                if dashed == answer:
                    break
            else:#處理沒猜中的，命要變少
                times += 1
                print("There is no " + guess_alpha + "'s in the word.")
        else:
            break

    if dashed == answer:
        print("You win!!")
        print("The answer is: " +str(answer))
    else:
        print("You are completely hung :(")
        print("The answer is: "+str(answer))

def random_word():
    num = random.choice(range(9))
    if num == 0:
        return "NOTORIOUS"
    elif num == 1:
        return "GLAMOROUS"
    elif num == 2:
        return "CAUTIOUS"
    elif num == 3:
        return "DEMOCRACY"
    elif num == 4:
        return "BOYCOTT"
    elif num == 5:
        return "ENTHUSIASTIC"
    elif num == 6:
        return "HOSPITALITY"
    elif num == 7:
        return "BUNDLE"
    elif num == 8:
        return "REFUND"


# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    main()

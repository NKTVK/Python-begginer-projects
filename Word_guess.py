import random

def list_out(lis):
    s = ""
    for el in lis:
        s = s + el + " "
    print(s)

def game (right_word):
    print(f"I choose the word, try to guess it by characters. In word {len(right_word)} characters")
    u_word = []
    for i in range(len(right_word)):
        u_word.append("_")
    k = 0

    while "".join(u_word) != right_word:
        list_out(u_word)
        c = input("type character: ")
        if c == right_word[k]:
            u_word[k] = c
            k+=1
            print(f"charecter {c} is {k} character")
        else:
            print(f"charecter {c} is wrong character!")
    print(f"Word {"".join(u_word)} is correct, you win!")

words = ["sunshine", "adventure", "whisper", "bicycle", "guitar", "journey", "butterfly", "mountain", "keyboard", "universe", "chocolate", "dragonfly", "harmony", "velocity", "quasar", "xylophone", "wonder", "zephyr", "echo", "fantasy"]
name = input("Welcome to word guess game!\nWhat is your name?: ")

print(f"Hello, {name}. I have list of words.")
list_out(words)

g_word = words[random.randint(0, len(words))]

game(g_word)
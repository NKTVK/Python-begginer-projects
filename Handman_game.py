import random

def out (lst):
    s = ""
    for el in lst:
        s+=el
    return s

names = "Артём София Матвей Анна Кирилл Алиса Дмитрий Виктория Иван Полина Александр Екатерина Максим Мария Михаил Дарья Лев Варвара Марк Анастасия Тимофей Александра Никита Ксения Роман Алёна Владимир Ульяна Егор Вероника"

names_list = names.split(" ")
number  = random.randint(0,len(names_list))

print("Добро пожалвать в игру Висельник! Сегодня тебе надо будет отгадать имя, которое я выбрал случайно. У тебя будет ограниченное количество попыток, так что постарайся не проиграть!")

name = list(names_list[number])
tryes = len(name) + 2
print(f"Тебе выпало имя, состоящее из {tryes - 2} букв. у тебя {tryes} попыток.")
print(name)
user_word = []
for i in range(tryes - 2):
    user_word.append("_")

while tryes > 0 and names_list[number] != ''.join(user_word):
    print(f"Загаданное имя: {out(user_word)}")
    user_letter = input("Введите вашу букву: ")
    if user_letter in name:
        index = name.index(user_letter)
        user_word[index] = user_letter
        name[index] = " "
    else:
        print(f"Буквы {user_letter} в загаданном имени нет(")
    tryes -= 1
if tryes > 0:
    print(f"Вы выйграли! Правильное слово {out(user_word)}")
else:
    print("Вы проиграли!")
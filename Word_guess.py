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
    print(f"Word is correct, you win!")

words = [
    "привет", "мир", "программа", "язык", "компьютер",
    "список", "слово", "пример", "работа", "данные",
    "файл", "код", "разработка", "алгоритм", "система",
    "информация", "технология", "процесс", "метод", "решение",
    "задача", "проект", "интерфейс", "база", "сеть",
    "безопасность", "тестирование", "ошибка", "функция", "класс",
    "объект", "переменная", "цикл", "условие", "массив",
    "строка", "число", "логика", "синтаксис", "библиотека",
    "фреймворк", "модуль", "пакет", "импорт", "экспорт",
    "сервер", "клиент", "браузер", "приложение", "платформа",
    "облако", "байт", "бит", "память", "процессор",
    "диск", "экран", "клавиатура", "мышь", "принтер",
    "скорость", "время", "дата", "формат", "размер",
    "цвет", "графика", "звук", "видео", "анимация",
    "игра", "сайт", "страница", "ссылка", "поиск",
    "сообщение", "почта", "чат", "форум", "блог",
    "новость", "статья", "документ", "отчет", "презентация",
    "таблица", "график", "диаграмма", "статистика", "анализ",
    "результат", "успех", "проблема", "вопрос", "ответ",
    "помощь", "обучение", "курс", "урок", "задание"
]
name = input("Welcome to word guess game!\nWhat is your name?: ")

print(f"Hello, {name}. I have list of words.")
#list_out(words)

g_word = words[random.randint(0, len(words))]

game(g_word)
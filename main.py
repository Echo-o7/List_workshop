import numpy
import random
import data
import show

temperatures = data.get_temperatures()
cities = data.get_cities()
games = data.get_games()
shopping = data.get_shopping_list()
Shopping = data.remove_shopping_list()
scores = data.get_scores()
path_loop = True

while path_loop == True:
    print("Look at the code to see the different paths")
    Path = input("Path ")
    if Path == "1": #1)
        print(["Minecraft", "Peak", "Rounds", "Risk of Rain Returns", "Risk of Rain 2"])
        print(len(["Minecraft", "Peak", "Rounds", "Risk of Rain Returns", "Risk of Rain 2"]))
    elif Path == "2": #2.
        animals = ["hund", "katt", "häst", "kanin"]
        print(animals[0])
        print(animals[2])
        print(animals[-1])
    elif Path == "3": #2.
        colors = ["röd", "blå", "grön"]
        colors[1] = "gul"
        print(colors)
    elif Path == "4": #2)
        Games = ["Minecraft", "Peak", "Rounds", "Risk of Rain Returns", "Risk of Rain 2"]
        print(Games[0])
        print(Games[2])
        print(Games[4])
        Games[1] = "TABS"
        print(Games)
    elif Path == "5": #3.
        print(temperatures)
    elif Path == "6": #3.
        print(cities)
    elif Path == "7": #3)
        print(games)
        print(len(games))
    elif Path == "8": #4.
        score = [1, 5, 3, 19, 13, 23, 26, 7]
        score.append(6)
        score.insert(4,10)
        print(score)
    elif Path == "9": #4)
        print(shopping)
    elif Path == "10": #5.
        nameS = ["Anna", "Erik", "Sara", "Johan"]
        nameS.pop(1)
        print(nameS)
    elif Path == "11": #5.
        namEs = ["Anna", "Erik", "Sara", "Johan"]
        removed_name = namEs.pop(1)
        print("Borttaget namn:", removed_name)
        print("Kvar i listan:", namEs)
    elif Path == "12": #5)
        print(Shopping)
    elif Path == "13": #6.
        fruits = ["äpple", "banan", "päron", "banan", "apelsin", "vindruvor", "äpple"]
        for fruit in fruits:
            print(fruit)
    elif Path == "14": #6.
        prices = [10, 25, 15, 30]
        for price in prices:
            print(price*2)
    elif Path == "15": #6.
        prices = [5, 10, 25, 15, 30, 45, 20]
        for price in prices:
            if price < 20:
                print(price+10)
    elif Path == "16": #6)
        for score in scores:
            if score > 50:
                print(score*2)
            print("original scores")
        for score in scores:
            if score > 50:
                print(score)
        print("other way")
        for score in scores:
            if score*2 > 50:
                print(score*2)
        print("original number the other way")
        for score in scores:
            if score*2 > 50:
                print(score)
    elif Path == "17": #7.
        values = [12, 18, 9, 24, 15, 71, 78, 16, 63, 94, 24]
        print(len(values))
        print(sum(values))
        print(min(values))
        print(max(values))
        average = sum(values) / len(values)
        print("Medelvärde:", average)
        values.sort()
        print(values)
    elif Path == "18": #7.
        values = [12, 18, 9, 24, 15, 21, 74, 37, 85, 37, 85]
        sorted_values = sorted(values)
        print("Sorterad lista:", sorted_values)
        print("Ursprunglig lista:", values)
    elif Path == "19": #7)
        middle =  sum(temperatures) / len(temperatures)
        print("antalen temperaturer är ", len(temperatures))
        print("högsta temperaturen är", max(temperatures))
        print("minsta temperaturen är ", min(temperatures))
        print("medeltemperaturen är ", middle)
        print("alla temperaturer över medeltemperaturen är : ")
        for temperature in temperatures:
            if middle < temperature:
                print(temperature)
    elif Path == "20": #8.
        names = []
        for i in range(3):
          name = input("Skriv ett namn: ")
          names.append(name)

        print("Du skrev in:")

        for name in names:
            print(name)
    elif Path == "21": #8.
        numbers = []
        for i in range(3):
            number = int(input("Skriv ett heltal: "))
            numbers.append(number)
        print("Talen:", numbers)
        print("Summan:", sum(numbers))
    elif Path == "22": #8)
        scores1 = data.collect_scores()
        for score in scores1:
            print(score)
        print("högsta är", max(scores1))
        print("minsta är", min(scores1))
        print("summan är", sum(scores1)/len(scores1))
    elif Path == "23": #9.
        show.show_temperatures(temperatures)
    elif Path == "24": #9.
        show.show_Temperatures(temperatures)
    elif Path == "25": #9)
        data.get_scores()
        show.show_scores(scores)
    path_loop = False
    #WIP
    #tired making it so it asked if you wanted to loop or not, but it doesn't want to do the choice you said
import random
import numpy

def show_temperatures(temperatures):
    print("Temperaturer:")
    for temperature in temperatures:
        print("Temperaturen är : ", temperature, "grader")
def show_Temperatures(temperatures):
    print("Temperaturer : ")
    print(max(temperatures))
    print(min(temperatures))
def show_scores(scores):
    print("the different scores are :", scores)
    print("the amout of scores are :", len(scores))
    print("the smallest score is :", min(scores))
    print("the biggest score is :",max(scores))
    print("the scores put together is :",sum(scores))
    print("the average score is :", sum(scores)/len(scores))
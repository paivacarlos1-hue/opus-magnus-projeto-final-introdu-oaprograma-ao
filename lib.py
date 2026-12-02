import csv
import random

def carrega_jogadores():
    jogadores = []
    with open("jogadores.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            jogadores.append(row)
    return jogadores
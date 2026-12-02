import csv
import random

def carrega_jogadores():
    jogadores = []
    with open("jogadores.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            jogadores.append(row)
    return jogadores

# Geração inicial do baralho
baralho1 = []

def g_numero():
    numero = random.randint(0, 12)
    return numero

def g_cor():
    cor = random.randint(0, 3)
    if cor == 0:
        return "Azul"
    elif cor == 1:
        return "Verde"
    elif cor == 2:
        return "Vermelho"
    elif cor == 3:
        return "Amarelo"

def add_carta(n, c):
    if c == 'Preto':
        baralho1.append(f'{n}')
    else:
        baralho1.append(f'{n} {c}')

def g_carta():
    numero = g_numero()
    cor = g_cor()
    if numero == 10: # +2
        numero = '+2'
        add_carta(numero, cor)
    elif numero == 11: # +4
        numero = '+4'
        add_carta(numero, cor)
    elif numero == 12: # Mudança de cor
        numero = 'Mudança de cor'
        cor = 'Preto'
        add_carta(numero, cor)
    else:
        add_carta(numero, cor)

for i in range(7):
    g_carta()

# print(baralho1)

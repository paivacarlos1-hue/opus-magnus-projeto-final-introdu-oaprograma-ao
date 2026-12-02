# Jogadores no CSV
import csv
import random

def carrega_jogadores():
    jogadores = []
    with open("jogadores.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            jogadores.append(row)
    return jogadores

# Geração inicial das regras e do baralho
baralho1 = []
baralho2 = []
vez = True # PRECISA DE ALTERAÇÃO: inicialmente, a ideia é que 'True' é sua vez, e 'False' e a vez do bot. Se quiser deixar como está, "importe" vez também (lib.vez)

def failsafe(t): # t: Texto (mensagem incorreta)
    return 'f"{t}": Entrada inválida, tente novamente!'

def g_numero():
    numero = random.randint(0, 13)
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

def add_carta(n, c, l): # n: Número, c: Cor, l: Baralho (lista)
    if c == 'Preto':
        l.append(f'{n}')
    else:
        l.append(f'{n} {c}')

def g_carta(l): # l: Baralho (lista)
    numero = g_numero()
    cor = g_cor()
    if numero == 10: # +2
        numero = '+2'
        add_carta(numero, cor, l)
    elif numero == 11: # +4
        numero = '+4'
        add_carta(numero, cor, l)
    elif numero == 12: # Mudança de cor
        numero = 'Carta de mudança de cor'
        cor = 'Preto'
        add_carta(numero, cor, l)
    elif numero == 13: # Bloqueio
        numero = 'Bloqueio'
        add_carta(numero, cor, l)
    else:
        add_carta(numero, cor, l)

def f_coringa(q, l): # q: Quantidade (2 ou 4), l: Baralho (lista)
    for i in range(q):
        g_carta(l)

def f_mudanca(l): # l: Baralho (lista)
    while True:
        n_cor = input('Qual a cor? ').strip().lower()
        if n_cor in ('amarelo', 'azul', 'verde', 'vermelho'):
            return n_cor
        else:
            print(failsafe(n_cor))

def f_bloqueio(l1): # l1: Quem usou a carta
    global vez
    if vez and l1 == baralho1:
        vez = True
    else:
        vez = False

def g_baralho(l):
    for i in range(7):
        g_carta(l)
    
# Cria o seu baralho
g_baralho(baralho1)

# Cria o baralho do bot
g_baralho(baralho2)

# Exibição
print('=== Seu baralho ===')
for i in range(len(baralho1)):
    print(f'- {baralho1[i]}')
print('=== === ===')

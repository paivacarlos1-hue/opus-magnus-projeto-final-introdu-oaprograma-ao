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
cartas_jogadas = []
vez = True # PRECISA DE ALTERAÇÃO: inicialmente, a ideia é que 'True' é sua vez, e 'False' e a vez do bot. Se quiser deixar como está, "importe" vez também (lib.vez)

def failsafe(t, m='Entrada inválida, tente novamente!'): # t: Termo incorreto, m: Mensagem
    return 'f"{t}": {m}'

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

def g_baralho(l): # l: Baralho (lista)
    for i in range(7):
        g_carta(l)

def jogada_valida(c): # c: Carta a jogar
    ultima_c = cartas_jogadas[-1]
    # Essa parte não está otimizada! 0_o
    if (('0' in ultima_c and '0' in c) or ('1' in ultima_c and '1' in c) or ('2' in ultima_c and '2' in c) or ('3' in ultima_c and '3' in c) or ('4' in ultima_c and '4' in c) or ('5' in ultima_c and '5' in c) or ('6' in ultima_c and '6' in c) or ('7' in ultima_c and '7' in c) or ('8' in ultima_c and '8' in c) or ('9' in ultima_c and '9' in c)) or (('Vermelho' in ultima_c and 'Vermelho' in c) or ('Verde' in ultima_c and 'Verde' in c) or ('Azul' in ultima_c and 'Azul' in c) or ('Amarelo' in ultima_c and 'Amarelo' in c)) or ('Carta de mudança de cor' in c):
        return True
    else:
        return False

def jogar_carta(j=False, p=len(baralho1)-1, l=baralho2): # j: Jogador (True para você, False para bot), p: Posição (só necessária caso j seja True), l: Baralho (lista)
    if j:
        while True:
            pos = input('Qual carta deseja jogar? (Por ordem numérica; ex: primeira carta, número 1, sem começar pelo 0)').strip()
            if pos.isdigit():
                pos = int(pos) - 1
                if 1 <= pos + 1 <= len(l):
                    c_ajogar = l[pos]
                    if jogada_valida(c_ajogar):
                        c_jogada = l.pop(pos)
                        cartas_jogadas.append(c_jogada)
                        return c_jogada
                    else:
                        failsafe(c_ajogar, 'Jogada inválida, tente novamente com outra carta!')
                else:
                    failsafe(pos)
            else:
                failsafe(pos)
    else:
        # Bot
        jogadas_validas = []
        for i in range(len(l)):
            if jogada_valida(l[i]):
                jogadas_validas.append(l[i])
        c_escolhida = random.randint(0, len(jogadas_validas)-1)
        return jogadas_validas[c_escolhida]

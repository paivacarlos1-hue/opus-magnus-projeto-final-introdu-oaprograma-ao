# Fluxo principal
# Funções e variáveis necessárias
import lib
turno = lib.vez # True: você, False: bot
while turno == True:
    print('É a sua vez')
b1 = lib.baralho1
b2 = lib.baralho2
jogo = lib.cartas_jogadas
gerar_baralho = lib.g_baralho
fsafe = lib.failsafe
gerar_numero = lib.g_numero
gerar_cor = lib.g_cor
gerar_carta = lib.g_carta
adicionar_carta = lib.add_carta
coringa = lib.f_coringa
bloqueio = lib.f_bloqueio
mudanca = lib.f_mudanca
j_valida = lib.jogada_valida
jogada = lib.jogar_carta

# Cria o seu baralho
gerar_baralho(b1)

# Cria o baralho do bot
gerar_baralho(b2)

# Exibição
print('=== Seu baralho ===')
for i in range(len(b1)):
    print(f'- {b1[i]}')
print('=== === ===')
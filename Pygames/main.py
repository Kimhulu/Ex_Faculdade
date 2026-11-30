
import pygame

# ==========================================
# INICIALIZAR O PYGAME
# ==========================================

pygame.init()

# Configurações da janela
LARGURA = 960
ALTURA = 540
FPS = 60

ecra = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("CAT CLASH - THE CLANS WILL FIGHT")

relogio = pygame.time.Clock()

# ==========================================
# CORES
# ==========================================

BRANCO = (255, 255, 255)
PRETO = (20, 20, 25)

VERDE = (75, 110, 75)
VERDE_CLARO = (190, 210, 190)

CASTANHO = (130, 85, 55)
CINZENTO = (130, 135, 145)

VERMELHO = (190, 55, 55)
CINZA_ESCURO = (55, 55, 60)

# ==========================================
# CONFIGURAÇÕES DO JOGO
# ==========================================

CHAO = 440
GRAVIDADE = 0.8

VELOCIDADE = 5
FORCA_SALTO = -15

DANO_ATAQUE = 10
TEMPO_ATAQUE = 600

# ==========================================
# CRIAR OS JOGADORES
# ==========================================

jogador1 = pygame.Rect(180, CHAO - 45, 55, 45)
jogador2 = pygame.Rect(725, CHAO - 45, 55, 45)

# Vida dos jogadores
vida1 = 100
vida2 = 100

# Velocidade vertical
velocidade_y1 = 0
velocidade_y2 = 0

# Verificar se estão no chão
no_chao1 = True
no_chao2 = True

# Direção dos gatos
direcao1 = 1
direcao2 = -1

# Temporizadores dos ataques
ultimo_ataque1 = -TEMPO_ATAQUE
ultimo_ataque2 = -TEMPO_ATAQUE

# ==========================================
# FUNÇÃO PARA DESENHAR UM GATO
# ==========================================

def desenhar_gato(rect, cor, direcao):

    # Corpo
    pygame.draw.rect(ecra, cor, rect)

    # Cabeça
    cabeca = pygame.Rect(rect.x + 35, rect.y - 15, 30, 30)

    if direcao == 1:
        cabeca.x = rect.x + 35
    else:
        cabeca.x = rect.x - 10

    pygame.draw.rect(ecra, cor, cabeca)

    # Orelha esquerda
    pygame.draw.polygon(ecra, cor, [
        (cabeca.x + 3, cabeca.y + 5),
        (cabeca.x + 5, cabeca.y - 8),
        (cabeca.x + 15, cabeca.y + 5)
    ])

    # Orelha direita
    pygame.draw.polygon(ecra, cor, [
        (cabeca.x + 18, cabeca.y + 5),
        (cabeca.x + 27, cabeca.y - 8),
        (cabeca.x + 28, cabeca.y + 5)
    ])

    # Olho
    olho_x = cabeca.x + 20 if direcao == 1 else cabeca.x + 6

    pygame.draw.rect(
        ecra,
        PRETO,
        (olho_x, cabeca.y + 10, 4, 4)
    )

    # Cauda
    if direcao == 1:
        cauda = pygame.Rect(rect.x - 12, rect.y + 10, 15, 8)
    else:
        cauda = pygame.Rect(rect.right - 3, rect.y + 10, 15, 8)

    pygame.draw.rect(ecra, cor, cauda)


# ==========================================
# FUNÇÃO PARA DESENHAR AS BARRAS DE VIDA
# ==========================================

def desenhar_vida(x, y, vida):

    # Fundo da barra
    pygame.draw.rect(
        ecra,
        VERMELHO,
        (x, y, 300, 20)
    )

    # Vida restante
    pygame.draw.rect(
        ecra,
        VERDE,
        (x, y, max(0, vida) * 3, 20)
    )


# ==========================================
# FUNÇÃO PARA REALIZAR UM ATAQUE
# ==========================================

def atacar(atacante, adversario, direcao):

    if direcao == 1:
        ataque = pygame.Rect(
            atacante.right,
            atacante.y,
            35,
            35
        )
    else:
        ataque = pygame.Rect(
            atacante.left - 35,
            atacante.y,
            35,
            35
        )

    # Verificar se o ataque atingiu o adversário
    if ataque.colliderect(adversario):
        return DANO_ATAQUE

    return 0


# ==========================================
# LOOP PRINCIPAL DO JOGO
# ==========================================

a_jogar = True

while a_jogar:

    # Controlar a velocidade do jogo
    relogio.tick(FPS)

    # ======================================
    # EVENTOS
    # ======================================

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            a_jogar = False

        if evento.type == pygame.KEYDOWN:

            tempo_atual = pygame.time.get_ticks()

            # ATAQUE DO JOGADOR 1
            if evento.key == pygame.K_f and vida1 > 0 and vida2 > 0:

                if tempo_atual - ultimo_ataque1 >= TEMPO_ATAQUE:

                    vida2 -= atacar(
                        jogador1,
                        jogador2,
                        direcao1
                    )

                    ultimo_ataque1 = tempo_atual

            # ATAQUE DO JOGADOR 2
            if evento.key == pygame.K_k and vida1 > 0 and vida2 > 0:

                if tempo_atual - ultimo_ataque2 >= TEMPO_ATAQUE:

                    vida1 -= atacar(
                        jogador2,
                        jogador1,
                        direcao2
                    )

                    ultimo_ataque2 = tempo_atual

    # ======================================
    # CONTROLAR OS JOGADORES
    # ======================================

    teclas = pygame.key.get_pressed()

    if vida1 > 0 and vida2 > 0:

        # JOGADOR 1

        if teclas[pygame.K_a]:
            jogador1.x -= VELOCIDADE

        if teclas[pygame.K_d]:
            jogador1.x += VELOCIDADE

        if teclas[pygame.K_w] and no_chao1:
            velocidade_y1 = FORCA_SALTO
            no_chao1 = False

        # JOGADOR 2

        if teclas[pygame.K_LEFT]:
            jogador2.x -= VELOCIDADE

        if teclas[pygame.K_RIGHT]:
            jogador2.x += VELOCIDADE

        if teclas[pygame.K_UP] and no_chao2:
            velocidade_y2 = FORCA_SALTO
            no_chao2 = False

    # ======================================
    # ATUALIZAR A DIREÇÃO DOS GATOS
    # ======================================

    if jogador1.centerx < jogador2.centerx:
        direcao1 = 1
        direcao2 = -1
    else:
        direcao1 = -1
        direcao2 = 1

    # ======================================
    # APLICAR GRAVIDADE
    # ======================================

    velocidade_y1 += GRAVIDADE
    jogador1.y += int(velocidade_y1)

    velocidade_y2 += GRAVIDADE
    jogador2.y += int(velocidade_y2)

    # ======================================
    # VERIFICAR CONTACTO COM O CHÃO
    # ======================================

    if jogador1.bottom >= CHAO:
        jogador1.bottom = CHAO
        velocidade_y1 = 0
        no_chao1 = True

    if jogador2.bottom >= CHAO:
        jogador2.bottom = CHAO
        velocidade_y2 = 0
        no_chao2 = True

    # ======================================
    # LIMITAR A MOVIMENTAÇÃO
    # ======================================

    jogador1.left = max(0, jogador1.left)
    jogador1.right = min(LARGURA, jogador1.right)

    jogador2.left = max(0, jogador2.left)
    jogador2.right = min(LARGURA, jogador2.right)

    # ======================================
    # DESENHAR O CENÁRIO
    # ======================================

    ecra.fill(VERDE_CLARO)

    # Chão da arena
    pygame.draw.rect(
        ecra,
        VERDE,
        (0, CHAO, LARGURA, ALTURA - CHAO)
    )

    # ======================================
    # DESENHAR AS BARRAS DE VIDA
    # ======================================

    fonte = pygame.font.SysFont("Arial", 22)

    texto_j1 = fonte.render("JOGADOR 1", True, PRETO)
    texto_j2 = fonte.render("JOGADOR 2", True, PRETO)

    ecra.blit(texto_j1, (40, 8))
    ecra.blit(texto_j2, (620, 8))

    desenhar_vida(40, 35, vida1)
    desenhar_vida(620, 35, vida2)

    # ======================================
    # DESENHAR OS GATOS
    # ======================================

    desenhar_gato(jogador1, CASTANHO, direcao1)
    desenhar_gato(jogador2, CINZENTO, direcao2)

    # ======================================
    # VERIFICAR O VENCEDOR
    # ======================================

    fonte_vitoria = pygame.font.SysFont("Arial", 36)

    if vida1 <= 0:

        texto = fonte_vitoria.render(
            "JOGADOR 2 VENCEU!",
            True,
            BRANCO
        )

        ecra.blit(texto, (310, 220))

    elif vida2 <= 0:

        texto = fonte_vitoria.render(
            "JOGADOR 1 VENCEU!",
            True,
            BRANCO
        )

        ecra.blit(texto, (310, 220))

    # ======================================
    # ATUALIZAR O ECRÃ
    # ======================================

    pygame.display.flip()


# ==========================================
# ENCERRAR O PYGAME
# ==========================================

pygame.quit()

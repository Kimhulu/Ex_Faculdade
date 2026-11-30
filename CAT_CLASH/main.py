import pygame, sys
from config import *
from classes.jogador import Jogador
from classes.inimigo import Inimigo
from sistemas.selecao import PERSONAGENS
from sistemas.historia import CAPITULOS
from sistemas.combate import aplicar_ataque
from sistemas.colisoes import manter_na_tela, resolver_colisao_jogadores
from menus.menu_principal import MenuPrincipal
from menus.menu_jogo import MenuJogo
from menus.interface import desenhar_interface, desenhar_cenario, desenhar_mensagem

pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(TITULO)
relogio = pygame.time.Clock()
menu, pausa = MenuPrincipal(), MenuJogo()
estado, modo, dois_jogadores = "menu", "arena", False
indice_p1, indice_p2, capitulo = 0, 1, 0
p1 = p2 = inimigo = None
vencedor = ""

def iniciar_partida():
    global p1, p2, inimigo, estado, vencedor
    p1 = Jogador(150, CHAO_Y-48, PERSONAGENS[indice_p1], CONTROLOS_P1, "Jogador 1")
    if dois_jogadores:
        p2 = Jogador(740, CHAO_Y-48, PERSONAGENS[indice_p2], CONTROLOS_P2, "Jogador 2")
        inimigo = None
    else:
        dados = CAPITULOS[capitulo]["inimigo"] if modo == "historia" else PERSONAGENS[(indice_p1+1) % len(PERSONAGENS)]
        inimigo = Inimigo(740, CHAO_Y-48, dados)
        p2 = None
    vencedor, estado = "", "jogo"

def alvo2():
    return p2 if dois_jogadores else inimigo

def desenhar_selecao():
    tela.fill(COR_FUNDO)
    f = pygame.font.SysFont("arial", 28, bold=True)
    titulo = f.render("ESCOLHA OS GATOS", True, BRANCO)
    tela.blit(titulo, (LARGURA//2-titulo.get_width()//2, 45))
    linhas = ["P1: A/D escolhe | ENTER inicia", "TAB alterna contra computador / 2 jogadores",
              "P2: setas esquerda/direita escolhem | ESC volta"]
    for i, linha in enumerate(linhas):
        img = pygame.font.SysFont("arial", 18).render(linha, True, BRANCO)
        tela.blit(img, (LARGURA//2-img.get_width()//2, 100+i*27))
    for i, dados in enumerate(PERSONAGENS):
        x, y = 100+i*190, 285
        pygame.draw.ellipse(tela, dados["cor"], (x, y, 88, 52))
        pygame.draw.circle(tela, dados["cor"], (x+74, y+5), 19)
        nome = pygame.font.SysFont("arial", 20).render(dados["nome"], True, BRANCO)
        tela.blit(nome, (x+44-nome.get_width()//2, y+62))
        if i == indice_p1: pygame.draw.rect(tela, AMARELO, (x-7,y-7,102,92), 3)
        if dois_jogadores and i == indice_p2: pygame.draw.rect(tela, AZUL, (x-12,y-12,112,102), 3)
    texto = "DOIS JOGADORES" if dois_jogadores else "CONTRA COMPUTADOR"
    img = f.render(texto, True, AMARELO)
    tela.blit(img, (LARGURA//2-img.get_width()//2, 465))

rodando = True
while rodando:
    agora = pygame.time.get_ticks()
    for ev in pygame.event.get():
        if ev.type == pygame.QUIT: rodando = False
        elif estado == "menu":
            acao = menu.evento(ev)
            if acao == "arena": modo, estado = "arena", "selecao"
            elif acao == "historia": modo, capitulo, estado = "historia", 0, "selecao"
            elif acao == "sair": rodando = False
        elif estado == "selecao" and ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE: estado = "menu"
            elif ev.key == pygame.K_TAB: dois_jogadores = not dois_jogadores
            elif ev.key == pygame.K_a: indice_p1 = (indice_p1-1) % len(PERSONAGENS)
            elif ev.key == pygame.K_d: indice_p1 = (indice_p1+1) % len(PERSONAGENS)
            elif dois_jogadores and ev.key == pygame.K_LEFT: indice_p2 = (indice_p2-1) % len(PERSONAGENS)
            elif dois_jogadores and ev.key == pygame.K_RIGHT: indice_p2 = (indice_p2+1) % len(PERSONAGENS)
            elif ev.key == pygame.K_RETURN: iniciar_partida()
        elif estado == "jogo":
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE: pausa.resetar(); estado = "pausa"
                elif ev.key == CONTROLOS_P1["ataque"]: aplicar_ataque(p1, alvo2(), agora)
                elif dois_jogadores and ev.key == CONTROLOS_P2["ataque"]: aplicar_ataque(p2, p1, agora)
        elif estado == "pausa":
            acao = pausa.evento(ev)
            if acao == "continuar": estado = "jogo"
            elif acao == "menu": estado = "menu"
            elif acao == "sair": rodando = False
        elif estado == "resultado" and ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE: estado = "menu"
            elif ev.key == pygame.K_RETURN:
                if modo == "historia" and not dois_jogadores and vencedor == "Jogador 1":
                    capitulo += 1
                    if capitulo < len(CAPITULOS): iniciar_partida()
                    else: estado = "final"
                else: estado = "selecao"
        elif estado == "final" and ev.type == pygame.KEYDOWN:
            if ev.key in (pygame.K_RETURN, pygame.K_ESCAPE): estado = "menu"

    if estado == "jogo":
        teclas = pygame.key.get_pressed()
        p1.atualizar(teclas)
        segundo = alvo2()
        if dois_jogadores:
            p2.atualizar(teclas)
            resolver_colisao_jogadores(p1, p2)
        else: inimigo.atualizar(p1, agora)
        manter_na_tela(p1); manter_na_tela(segundo)
        if p1.vida <= 0:
            vencedor = "Jogador 2" if dois_jogadores else "Computador"; estado = "resultado"
        elif segundo.vida <= 0:
            vencedor = "Jogador 1"; estado = "resultado"

    if estado == "menu": menu.desenhar(tela)
    elif estado == "selecao": desenhar_selecao()
    elif estado in ("jogo", "pausa", "resultado"):
        desenhar_cenario(tela); p1.desenhar(tela); alvo2().desenhar(tela)
        desenhar_interface(tela, p1, alvo2(), modo, capitulo)
        if estado == "pausa": pausa.desenhar(tela)
        elif estado == "resultado": desenhar_mensagem(tela, vencedor+" venceu!", "ENTER continua | ESC menu")
    elif estado == "final":
        tela.fill(COR_FUNDO); desenhar_mensagem(tela, "FIM DA HISTORIA!", "ENTER para voltar ao menu")
    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
sys.exit()

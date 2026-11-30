import pygame
from config import *
def desenhar_cenario(tela):
    tela.fill(COR_CEU); pygame.draw.circle(tela,(225,213,154),(800,90),42)
    pygame.draw.rect(tela,COR_CHAO,(0,CHAO_Y,LARGURA,ALTURA-CHAO_Y))
    for x in range(30,LARGURA,145):
        pygame.draw.circle(tela,(55,91,66),(x,CHAO_Y-18),38)
        pygame.draw.circle(tela,(55,91,66),(x+35,CHAO_Y-8),30)
def desenhar_barra(tela,x,y,gato,cor):
    pygame.draw.rect(tela,PRETO,(x,y,300,22),border_radius=5)
    w=int(300*max(0,gato.vida)/gato.vida_maxima); pygame.draw.rect(tela,cor,(x,y,w,22),border_radius=5)
    f=pygame.font.SysFont("arial",18,bold=True); tela.blit(f.render(f"{gato.nome} {gato.vida}/{gato.vida_maxima}",True,BRANCO),(x,y-24))
def desenhar_interface(tela,p1,p2,modo,capitulo):
    desenhar_barra(tela,25,42,p1,(75,175,95)); desenhar_barra(tela,LARGURA-325,42,p2,(190,75,75))
    f=pygame.font.SysFont("arial",16); nome="HISTORIA" if modo=="historia" else "ARENA"
    if modo=="historia": nome+=f" {capitulo+1}/3"
    img=f.render(nome,True,BRANCO); tela.blit(img,(LARGURA//2-img.get_width()//2,15))
    d=f.render("ESC pausa | P1: F ataque/G defesa | P2: 0 numérico/Shift direito",True,BRANCO)
    tela.blit(d,(LARGURA//2-d.get_width()//2,ALTURA-24))
def desenhar_mensagem(tela,titulo,subtitulo):
    camada=pygame.Surface((LARGURA,ALTURA),pygame.SRCALPHA); camada.fill((0,0,0,185)); tela.blit(camada,(0,0))
    f=pygame.font.SysFont("arial",42,bold=True); g=pygame.font.SysFont("arial",22)
    a=f.render(titulo,True,AMARELO); b=g.render(subtitulo,True,BRANCO)
    tela.blit(a,(LARGURA//2-a.get_width()//2,210)); tela.blit(b,(LARGURA//2-b.get_width()//2,275))

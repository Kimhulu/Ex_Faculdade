import pygame
from config import *
class MenuJogo:
    def __init__(self): self.opcoes=["Continuar","Menu principal","Sair"]; self.selecionada=0; self.fonte=pygame.font.SysFont("arial",30,bold=True)
    def resetar(self): self.selecionada=0
    def evento(self,e):
        if e.type==pygame.KEYDOWN:
            if e.key==pygame.K_UP: self.selecionada=(self.selecionada-1)%3
            elif e.key==pygame.K_DOWN: self.selecionada=(self.selecionada+1)%3
            elif e.key==pygame.K_RETURN: return ["continuar","menu","sair"][self.selecionada]
    def desenhar(self,tela):
        camada=pygame.Surface((LARGURA,ALTURA),pygame.SRCALPHA); camada.fill((0,0,0,175)); tela.blit(camada,(0,0))
        titulo=self.fonte.render("PAUSADO",True,BRANCO); tela.blit(titulo,(LARGURA//2-titulo.get_width()//2,150))
        for i,o in enumerate(self.opcoes):
            img=self.fonte.render(o,True,AMARELO if i==self.selecionada else BRANCO)
            tela.blit(img,(LARGURA//2-img.get_width()//2,220+i*52))

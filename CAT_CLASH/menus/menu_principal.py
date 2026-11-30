import pygame
from config import *
class MenuPrincipal:
    def __init__(self):
        self.opcoes=["Arena","Historia","Sair"]; self.selecionada=0
        self.fonte=pygame.font.SysFont("arial",34, bold=True); self.titulo=pygame.font.SysFont("arial",58,bold=True)
    def evento(self,e):
        if e.type==pygame.KEYDOWN:
            if e.key in (pygame.K_UP,pygame.K_w): self.selecionada=(self.selecionada-1)%3
            elif e.key in (pygame.K_DOWN,pygame.K_s): self.selecionada=(self.selecionada+1)%3
            elif e.key==pygame.K_RETURN: return ["arena","historia","sair"][self.selecionada]
    def desenhar(self,tela):
        tela.fill(COR_FUNDO); t=self.titulo.render("CAT CLASH",True,BRANCO)
        tela.blit(t,(LARGURA//2-t.get_width()//2,105))
        s=pygame.font.SysFont("arial",20).render("THE CLANS WILL FIGHT",True,AMARELO)
        tela.blit(s,(LARGURA//2-s.get_width()//2,170))
        for i,o in enumerate(self.opcoes):
            img=self.fonte.render(o,True,AMARELO if i==self.selecionada else BRANCO)
            tela.blit(img,(LARGURA//2-img.get_width()//2,260+i*58))

import pygame
from config import GRAVIDADE, FORCA_SALTO, VELOCIDADE, CHAO_Y, PRETO
class Gato:
    def __init__(self,x,y,dados,nome_exibicao=None):
        self.nome=nome_exibicao or dados["nome"]; self.cla=dados["cla"]; self.cor=dados["cor"]
        self.vida_maxima=dados.get("vida",100); self.vida=self.vida_maxima
        self.velocidade=dados.get("velocidade",VELOCIDADE); self.forca=dados.get("forca",1.0)
        self.rect=pygame.Rect(x,y,76,48); self.vel_y=0; self.no_chao=False
        self.direcao=1; self.defendendo=False; self.ultimo_ataque=-9999
    def aplicar_gravidade(self):
        self.vel_y+=GRAVIDADE; self.rect.y+=int(self.vel_y)
        if self.rect.bottom>=CHAO_Y: self.rect.bottom=CHAO_Y; self.vel_y=0; self.no_chao=True
        else: self.no_chao=False
    def saltar(self):
        if self.no_chao: self.vel_y=FORCA_SALTO; self.no_chao=False
    def desenhar(self,tela):
        pygame.draw.ellipse(tela,self.cor,self.rect)
        cx=self.rect.centerx+self.direcao*30; cy=self.rect.y+13
        pygame.draw.circle(tela,self.cor,(cx,cy),20)
        pygame.draw.polygon(tela,self.cor,[(cx-12,cy-12),(cx-17,cy-29),(cx-3,cy-18)])
        pygame.draw.polygon(tela,self.cor,[(cx+8,cy-17),(cx+19,cy-29),(cx+20,cy-8)])
        pygame.draw.circle(tela,PRETO,(cx+self.direcao*7,cy-2),3)
        pygame.draw.line(tela,self.cor,(self.rect.left+8,self.rect.centery),(self.rect.left-17*self.direcao,self.rect.centery-17),7)
        if self.defendendo: pygame.draw.circle(tela,(100,190,230),self.rect.center,43,3)

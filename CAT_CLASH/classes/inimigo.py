from classes.gato import Gato
from sistemas.combate import aplicar_ataque
from config import ALCANCE_ATAQUE
class Inimigo(Gato):
    def __init__(self,x,y,dados):
        super().__init__(x,y,dados,"Adversario")
    def atualizar(self,jogador,agora):
        distancia=jogador.rect.centerx-self.rect.centerx
        self.direcao=1 if distancia>0 else -1
        if abs(distancia)>ALCANCE_ATAQUE+12: self.rect.x+=self.direcao*max(2,self.velocidade-1)
        else: aplicar_ataque(self,jogador,agora)
        self.aplicar_gravidade()

from classes.gato import Gato
class Jogador(Gato):
    def __init__(self,x,y,dados,controlos,nome_exibicao):
        super().__init__(x,y,dados,nome_exibicao); self.controlos=controlos
    def atualizar(self,teclas):
        movimento=int(teclas[self.controlos["direita"]])-int(teclas[self.controlos["esquerda"]])
        self.rect.x+=movimento*self.velocidade
        if movimento: self.direcao=1 if movimento>0 else -1
        if teclas[self.controlos["saltar"]]: self.saltar()
        self.defendendo=teclas[self.controlos["defesa"]]
        self.aplicar_gravidade()

import pygame
TITULO = "CAT CLASH - THE CLANS WILL FIGHT"
LARGURA, ALTURA, FPS = 960, 540, 60
CHAO_Y, GRAVIDADE, VELOCIDADE, FORCA_SALTO = 465, 0.8, 5, -15
TEMPO_ATAQUE, DANO_ATAQUE, ALCANCE_ATAQUE = 550, 12, 48
COR_FUNDO=(31,42,39); COR_CEU=(113,153,160); COR_CHAO=(69,91,58)
BRANCO=(245,241,222); PRETO=(25,25,25); AMARELO=(245,204,75); AZUL=(90,165,230)
CONTROLOS_P1={"esquerda":pygame.K_a,"direita":pygame.K_d,"saltar":pygame.K_w,"ataque":pygame.K_f,"defesa":pygame.K_g}
CONTROLOS_P2={"esquerda":pygame.K_LEFT,"direita":pygame.K_RIGHT,"saltar":pygame.K_UP,"ataque":pygame.K_KP0,"defesa":pygame.K_RSHIFT}

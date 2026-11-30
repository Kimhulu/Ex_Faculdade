import pygame
from config import ALCANCE_ATAQUE
def criar_hitbox(atacante):
    if atacante.direcao>0: return pygame.Rect(atacante.rect.right,atacante.rect.y+7,ALCANCE_ATAQUE,34)
    return pygame.Rect(atacante.rect.left-ALCANCE_ATAQUE,atacante.rect.y+7,ALCANCE_ATAQUE,34)

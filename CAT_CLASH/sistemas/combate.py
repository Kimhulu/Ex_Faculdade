from classes.ataque import criar_hitbox
from config import TEMPO_ATAQUE,DANO_ATAQUE
def aplicar_ataque(atacante,alvo,agora):
    if atacante is None or alvo is None or agora-atacante.ultimo_ataque<TEMPO_ATAQUE: return False
    atacante.ultimo_ataque=agora
    if criar_hitbox(atacante).colliderect(alvo.rect):
        dano=int(DANO_ATAQUE*atacante.forca)
        if alvo.defendendo: dano=max(1,int(dano*0.25))
        alvo.vida=max(0,alvo.vida-dano); return True
    return False

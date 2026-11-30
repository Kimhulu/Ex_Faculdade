from config import LARGURA,CHAO_Y
def manter_na_tela(gato):
    gato.rect.left=max(0,gato.rect.left); gato.rect.right=min(LARGURA,gato.rect.right)
    if gato.rect.bottom>CHAO_Y: gato.rect.bottom=CHAO_Y
def resolver_colisao_jogadores(a,b):
    if a.rect.colliderect(b.rect):
        if a.rect.centerx<b.rect.centerx: a.rect.right=b.rect.left
        else: a.rect.left=b.rect.right

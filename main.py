
import os

# Permite receber comandos do controle mesmo quando
# a janela perde o foco.
os.environ["SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"] = "1"

import pygame
from pathlib import Path


# ==========================================
# CONFIGURAÇÕES
# ==========================================

PASTA = Path(__file__).parent / "imagens"

LARGURA = 800
ALTURA = 800

ZONA_MORTA = 0.25

FPS = 60

# Cor verde para remoção pelo Chroma Key do OBS
COR_FUNDO = (0, 255, 0)


# ==========================================
# INICIALIZAÇÃO
# ==========================================

pygame.init()
pygame.joystick.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Projeto MCVsbPy")

relogio = pygame.time.Clock()


# ==========================================
# INICIALIZAÇÃO DO CONTROLE
# ==========================================

if pygame.joystick.get_count() == 0:
    print("Nenhum controle foi encontrado!")
    pygame.quit()
    raise SystemExit

controle = pygame.joystick.Joystick(0)
controle.init()

print("Controle conectado:", controle.get_name())


# ==========================================
# CARREGAMENTO DAS 16 IMAGENS
# ==========================================

combinacoes = [
    "XXXX", "OXXX", "XOXX", "XXOX",
    "XXXO", "OOXX", "OXOX", "OXXO",
    "XOOX", "XOXO", "XXOO", "OOOX",
    "OOXO", "OXOO", "XOOO", "OOOO"
]

imagens = {}

for combinacao in combinacoes:
    caminho = PASTA / f"{combinacao}.png"

    if not caminho.exists():
        print(f"Imagem não encontrada: {caminho}")
        pygame.quit()
        raise SystemExit

    imagens[combinacao] = pygame.image.load(
        caminho
    ).convert_alpha()


# ==========================================
# FUNÇÕES
# ==========================================

def eixo_ativo(valor):
    return abs(valor) > ZONA_MORTA


def mostrar_imagem(combinacao):
    # Preenche a tela com verde puro.
    tela.fill(COR_FUNDO)

    # Desenha a imagem com transparência.
    tela.blit(imagens[combinacao], (0, 0))

    pygame.display.flip()


# ==========================================
# ESTADO INICIAL
# ==========================================

combinacao_atual = None

executando = True


# ==========================================
# LOOP PRINCIPAL
# ==========================================

while executando:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            executando = False

    # GRUPO 1
    grupo1 = (
        controle.get_button(2) or
        controle.get_button(1) or
        controle.get_button(0) or
        controle.get_button(3) or
        controle.get_button(11) or
        controle.get_button(9) or
        eixo_ativo(controle.get_axis(2)) or
        eixo_ativo(controle.get_axis(3))
    )

    # GRUPO 2
    grupo2 = (
        controle.get_button(5) or
        controle.get_button(7)
    )

    # GRUPO 3
    hat = controle.get_hat(0)

    grupo3 = (
        hat != (0, 0) or
        controle.get_button(10) or
        controle.get_button(8) or
        eixo_ativo(controle.get_axis(0)) or
        eixo_ativo(controle.get_axis(1))
    )

    # GRUPO 4
    grupo4 = (
        controle.get_button(4) or
        controle.get_button(6)
    )

    # MONTAGEM DA COMBINAÇÃO
    combinacao = (
        ("O" if grupo1 else "X") +
        ("O" if grupo2 else "X") +
        ("O" if grupo3 else "X") +
        ("O" if grupo4 else "X")
    )

    # ATUALIZAÇÃO DA IMAGEM
    if combinacao != combinacao_atual:

        mostrar_imagem(combinacao)

        combinacao_atual = combinacao

    relogio.tick(FPS)


# ==========================================
# ENCERRAMENTO
# ==========================================

pygame.quit()

import pygame
import sys
import math

pygame.init()

# TELA
info = pygame.display.Info()
LARGURA = info.current_w
ALTURA = info.current_h

tela = pygame.display.set_mode(
    (LARGURA, ALTURA),
    pygame.FULLSCREEN
)

pygame.display.set_caption("Last Night on Earth")
relogio = pygame.time.Clock()

# CORES
VINHO = (65, 5, 20)
VERMELHO = (190, 15, 35)
BRANCO = (245, 240, 240)
VINHO_CLARO = (110, 15, 35)

# FONTES
fonte_titulo = pygame.font.SysFont("serif", 65)
fonte_artista = pygame.font.SysFont("serif", 35)
fonte_original = pygame.font.SysFont("serif", 52)
fonte_traducao = pygame.font.SysFont("serif", 38)

# LETRA, TRADUÇÃO, TEMPO E SÍMBOLO
musica = [
    (16, 20, "I text a postcard sent to you",
     "Eu escrevi um cartão postal e enviei para você", "envelope"),

    (21, 24, "Did it go through?",
     "Você recebeu?", None),

    (25, 31, "Sendin' all my love to you",
     "Enviando todo meu amor para você", "envelope"),

    (33, 36, "You are the moonlight of my life",
     "Você é o luar da minha vida", "lua"),

    (37, 40, "Every night",
     "Todas as noites", "lua"),

    (41, 47, "Givin' all my love to you",
     "Dando todo meu amor para você", "coracao"),

    (48, 55, "My beatin' heart belongs to you",
     "Os batimentos do meu coração pertencem a você", "coracao"),

    (58, 64, "I walked for miles 'til I found you",
     "Eu andei por milhas até encontrar você", "estrada"),

    (64, 68, "I'm here to honour you",
     "Estou aqui para honrar você", None),

    (68, 73, "If I lose everything in the fire",
     "Se eu perder tudo no fogo", "fogo"),

    (74, 79, "I'm sendin' all my love to you",
     "Estou enviando todo o meu amor para você", "envelope"),

    (92, 97, "With every breath that I am worth",
     "Com cada respiração de que sou digno", None),

    (97, 100, "Here on Earth",
     "Aqui na Terra", "terra"),

    (101, 106, "I'm sendin' all my love to you",
     "Estou enviando todo o meu amor para você", "envelope"),

    (108, 113, "So if you dare to second-guess",
     "Se você se atrever a pensar duas vezes", None),

    (113, 117, "You can rest",
     "Você pode descansar", None),

    (117, 122, "Assured that all my love's for you",
     "Garantido que todo meu amor pertence a você", "coracao"),

    (125, 131, "My beatin' heart belongs to you",
     "Os batimentos do meu coração pertencem a você", "coracao"),

    (132, 139, "I walked for miles 'til I found you",
     "Eu andei por milhas até encontrar você", "estrada"),

    (140, 143, "I'm here to honour you",
     "Estou aqui para honrar você", None),

    (144, 148, "If I lose everything in the fire",
     "Se eu perder tudo no fogo", "fogo"),

    (149, 157, "I'm sendin' all my love to you",
     "Estou enviando todo o meu amor para você", "envelope"),

    (184, 191, "My beatin' heart belongs to you",
     "Os batimentos do meu coração pertencem a você", "coracao"),

    (192, 200, "I walked for miles 'til I found you",
     "Eu andei por milhas até encontrar você", "estrada"),

    (201, 204, "I'm here to honour you",
     "Estou aqui para honrar você", None),

    (204, 209, "If I lose everything in the fire",
     "Se eu perder tudo no fogo", "fogo"),

    # Fim provisório: 3:35
    (209, 215, "Did I ever make it through?",
     "Será que eu consegui?", "envelope")
]


# DESENHO DOS SÍMBOLOS

def desenhar_envelope(x, y):
    pygame.draw.rect(
        tela, VERMELHO,
        (x - 65, y - 42, 130, 84), 4
    )

    pygame.draw.line(
        tela, VERMELHO,
        (x - 65, y - 42), (x, y + 8), 4
    )

    pygame.draw.line(
        tela, VERMELHO,
        (x + 65, y - 42), (x, y + 8), 4
    )


def desenhar_lua(x, y):
    pygame.draw.circle(tela, VERMELHO, (x, y), 55)

    pygame.draw.circle(
        tela, VINHO, (x + 25, y - 18), 52
    )


def desenhar_coracao(x, y):
    pontos = []

    for angulo in range(0, 360, 3):
        t = math.radians(angulo)

        px = 16 * math.sin(t) ** 3
        py = (
            13 * math.cos(t)
            - 5 * math.cos(2 * t)
            - 2 * math.cos(3 * t)
            - math.cos(4 * t)
        )

        pontos.append((
            int(x + px * 5),
            int(y - py * 5)
        ))

    pygame.draw.polygon(tela, VERMELHO, pontos, 4)


def desenhar_estrada(x, y):
    pygame.draw.line(
        tela, VERMELHO,
        (x - 75, y + 65),
        (x - 25, y - 65), 4
    )

    pygame.draw.line(
        tela, VERMELHO,
        (x + 75, y + 65),
        (x + 25, y - 65), 4
    )

    pygame.draw.line(
        tela, BRANCO,
        (x, y + 55),
        (x, y - 55), 3
    )


def desenhar_fogo(x, y):
    pontos = [
        (x, y - 75),
        (x + 35, y - 15),
        (x + 25, y + 50),
        (x, y + 70),
        (x - 30, y + 40),
        (x - 35, y - 10)
    ]

    pygame.draw.polygon(tela, VERMELHO, pontos, 4)

    pygame.draw.polygon(
        tela, BRANCO,
        [
            (x, y + 35),
            (x + 12, y - 5),
            (x - 10, y + 5)
        ],
        2
    )


def desenhar_terra(x, y):
    pygame.draw.circle(tela, VERMELHO, (x, y), 65, 4)

    pygame.draw.arc(
        tela, VERMELHO,
        (x - 35, y - 60, 70, 120),
        0, math.pi * 2, 3
    )

    pygame.draw.arc(
        tela, VERMELHO,
        (x - 60, y - 30, 120, 60),
        0, math.pi * 2, 3
    )


def desenhar_simbolo(nome):
    x = LARGURA // 2
    y = ALTURA // 2 - 150

    if nome == "envelope":
        desenhar_envelope(x, y)

    elif nome == "lua":
        desenhar_lua(x, y)

    elif nome == "coracao":
        desenhar_coracao(x, y)

    elif nome == "estrada":
        desenhar_estrada(x, y)

    elif nome == "fogo":
        desenhar_fogo(x, y)

    elif nome == "terra":
        desenhar_terra(x, y)


# QUEBRA DE TEXTO

def quebrar_texto(texto, fonte, largura_maxima):
    palavras = texto.split()
    linhas = []
    linha = ""

    for palavra in palavras:
        teste = linha + " " + palavra if linha else palavra

        if fonte.size(teste)[0] <= largura_maxima:
            linha = teste
        else:
            linhas.append(linha)
            linha = palavra

    if linha:
        linhas.append(linha)

    return linhas


def escrever_centralizado(texto, fonte, cor, y):
    linhas = quebrar_texto(texto, fonte, LARGURA - 100)

    altura_linha = fonte.get_linesize()
    altura_total = len(linhas) * altura_linha

    inicio_y = y - altura_total // 2

    for i, linha in enumerate(linhas):
        imagem = fonte.render(linha, True, cor)

        retangulo = imagem.get_rect(
            center=(
                LARGURA // 2,
                inicio_y + i * altura_linha + altura_linha // 2
            )
        )

        tela.blit(imagem, retangulo)


# ABERTURA

def tela_abertura():
    tela.fill(VINHO)

    titulo = fonte_titulo.render(
        "LAST NIGHT ON EARTH", True, VERMELHO
    )

    artista = fonte_artista.render(
        "GREEN DAY", True, BRANCO
    )

    tela.blit(
        titulo,
        titulo.get_rect(center=(LARGURA // 2, ALTURA // 2 - 35))
    )

    tela.blit(
        artista,
        artista.get_rect(center=(LARGURA // 2, ALTURA // 2 + 35))
    )


# CENA DA MÚSICA

def desenhar_trecho(original, traducao, simbolo):
    tela.fill(VINHO)

    if simbolo:
        desenhar_simbolo(simbolo)

    escrever_centralizado(
        original,
        fonte_original,
        VERMELHO,
        ALTURA // 2
    )

    escrever_centralizado(
        traducao,
        fonte_traducao,
        BRANCO,
        ALTURA // 2 + 85
    )


# EXECUÇÃO AUTOMÁTICA

inicio_programa = pygame.time.get_ticks()

rodando = True

while rodando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    tempo = (pygame.time.get_ticks() - inicio_programa) / 1000

    if tempo < 16:
        tela_abertura()

    else:
        tela.fill(VINHO)

        for inicio, fim, original, traducao, simbolo in musica:

            if inicio <= tempo < fim:
                desenhar_trecho(
                    original,
                    traducao,
                    simbolo
                )
                break

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
sys.exit()
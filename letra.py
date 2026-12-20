import pygame
import sys
import textwrap

pygame.init()

# TELA
tela = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Last Night on Earth")

LARGURA, ALTURA = tela.get_size()

# CORES
VERMELHO = (190, 15, 35)
VINHO = (65, 5, 20)
BRANCO = (245, 240, 240)

# FONTES
titulo = pygame.font.SysFont("serif", 65, bold=True)
artista = pygame.font.SysFont("serif", 28)

fonte_original = pygame.font.SysFont("serif", 40)
fonte_traducao = pygame.font.SysFont("serif", 29)

relogio = pygame.time.Clock()

# LETRA E TRADUÇÃO
musica = [
    ("I text a postcard sent to you",
     "Eu mando uma mensagem de texto para um cartão postal enviado para você"),

    ("Did it go through?",
     "Isso passou?"),

    ("Sendin' all my love to you",
     "Enviando todo meu amor para você"),

    ("You are the moonlight of my life",
     "Você é o luar da minha vida"),

    ("Every night",
     "Todas as noites"),

    ("Givin' all my love to you",
     "Dando todo meu amor para você"),

    ("My beatin' heart belongs to you",
     "Meu coração batendo pertence a você"),

    ("I walked for miles 'til I found you",
     "Eu andei por quilômetros até encontrar você"),

    ("I'm here to honour you",
     "Estou aqui para homenageá-lo"),

    ("If I lose everything in the fire",
     "Se eu perder tudo no fogo"),

    ("I'm sendin' all my love to you",
     "Estou enviando todo o meu amor para você"),

    ("With every breath that I am worth",
     "Com cada respiração que valho"),

    ("Here on Earth",
     "Aqui na Terra"),

    ("I'm sendin' all my love to you",
     "Estou enviando todo o meu amor para você"),

    ("So if you dare to second-guess",
     "Então, se você se atreve a questionar"),

    ("You can rest",
     "Você pode descansar"),

    ("Assured that all my love's for you",
     "Garantido que todo meu amor é por você"),

    ("My beatin' heart belongs to you",
     "Meu coração batendo pertence a você"),

    ("I walked for miles 'til I found you",
     "Eu andei por quilômetros até encontrar você"),

    ("I'm here to honour you",
     "Estou aqui para homenageá-lo"),

    ("If I lose everything in the fire",
     "Se eu perder tudo no fogo"),

    ("I'm sendin' all my love to you",
     "Estou enviando todo o meu amor para você"),

    ("My beatin' heart belongs to you",
     "Meu coração batendo pertence a você"),

    ("I walked for miles 'til I found you",
     "Eu andei por quilômetros até encontrar você"),

    ("I'm here to honour you",
     "Estou aqui para homenageá-lo"),

    ("If I lose everything in the fire",
     "Se eu perder tudo no fogo"),

    ("Did I ever make it through?",
     "Eu já consegui passar?")
]


# CONTROLE DE EVENTOS
def verificar_eventos():
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()


# QUEBRA DE TEXTO
def quebrar_texto(texto, fonte, largura_maxima):
    palavras = texto.split()
    linhas = []
    linha_atual = ""

    for palavra in palavras:
        teste = linha_atual + " " + palavra

        if fonte.size(teste)[0] <= largura_maxima:
            linha_atual = teste.strip()
        else:
            if linha_atual:
                linhas.append(linha_atual)
            linha_atual = palavra

    if linha_atual:
        linhas.append(linha_atual)

    return linhas


# DESENHAR TEXTO CENTRALIZADO
def desenhar_texto(texto, fonte, cor, centro_y):
    linhas = quebrar_texto(texto, fonte, LARGURA - 100)

    altura_linha = fonte.get_linesize()
    altura_total = len(linhas) * altura_linha

    y = centro_y - altura_total // 2

    for linha in linhas:
        superficie = fonte.render(linha, True, cor)
        retangulo = superficie.get_rect(
            center=(LARGURA // 2, y + altura_linha // 2)
        )

        tela.blit(superficie, retangulo)
        y += altura_linha


# ABERTURA
def abertura():
    inicio = pygame.time.get_ticks()
    duracao = 3500

    while pygame.time.get_ticks() - inicio < duracao:
        verificar_eventos()

        tela.fill(VINHO)

        texto = titulo.render(
            "LAST NIGHT ON EARTH", True, VERMELHO
        )

        texto_artista = artista.render(
            "GREEN DAY", True, BRANCO
        )

        tela.blit(
            texto,
            texto.get_rect(
                center=(LARGURA // 2, ALTURA // 2 - 30)
            )
        )

        tela.blit(
            texto_artista,
            texto_artista.get_rect(
                center=(LARGURA // 2, ALTURA // 2 + 45)
            )
        )

        pygame.display.flip()
        relogio.tick(60)


# EXIBIR CADA TRECHO
def exibir_trecho(original, traducao, duracao=4000):
    inicio = pygame.time.get_ticks()

    while pygame.time.get_ticks() - inicio < duracao:
        verificar_eventos()

        tempo = pygame.time.get_ticks() - inicio

        # FADE IN
        opacidade = min(255, int(tempo / 700 * 255))

        tela.fill(VINHO)

        # TEXTOS
        texto_original = pygame.Surface(
            (LARGURA, ALTURA), pygame.SRCALPHA
        )

        texto_traduzido = pygame.Surface(
            (LARGURA, ALTURA), pygame.SRCALPHA
        )

        linhas_original = quebrar_texto(
            original, fonte_original, LARGURA - 100
        )

        linhas_traducao = quebrar_texto(
            traducao, fonte_traducao, LARGURA - 100
        )

        altura_original = len(linhas_original) * fonte_original.get_linesize()
        altura_traducao = len(linhas_traducao) * fonte_traducao.get_linesize()

        espacamento = 25

        altura_total = altura_original + espacamento + altura_traducao

        y = ALTURA // 2 - altura_total // 2

        for linha in linhas_original:
            superficie = fonte_original.render(
                linha, True, VERMELHO
            )
            superficie.set_alpha(opacidade)

            retangulo = superficie.get_rect(
                center=(LARGURA // 2, y + fonte_original.get_linesize() // 2)
            )

            tela.blit(superficie, retangulo)
            y += fonte_original.get_linesize()

        y += espacamento

        for linha in linhas_traducao:
            superficie = fonte_traducao.render(
                linha, True, BRANCO
            )
            superficie.set_alpha(opacidade)

            retangulo = superficie.get_rect(
                center=(LARGURA // 2, y + fonte_traducao.get_linesize() // 2)
            )

            tela.blit(superficie, retangulo)
            y += fonte_traducao.get_linesize()

        pygame.display.flip()
        relogio.tick(60)


# ENCERRAMENTO
def encerramento():
    inicio = pygame.time.get_ticks()
    duracao = 4000

    while pygame.time.get_ticks() - inicio < duracao:
        verificar_eventos()

        tela.fill(VINHO)

        texto = titulo.render(
            "LAST NIGHT ON EARTH", True, VERMELHO
        )

        texto_artista = artista.render(
            "GREEN DAY", True, BRANCO
        )

        tela.blit(
            texto,
            texto.get_rect(
                center=(LARGURA // 2, ALTURA // 2 - 30)
            )
        )

        tela.blit(
            texto_artista,
            texto_artista.get_rect(
                center=(LARGURA // 2, ALTURA // 2 + 45)
            )
        )

        pygame.display.flip()
        relogio.tick(60)


# EXECUÇÃO
abertura()

for original, traducao in musica:
    exibir_trecho(original, traducao, duracao=4000)

encerramento()

pygame.quit()
sys.exit()
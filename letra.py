import pygame
import sys
import math

pygame.init()

# ==========================================
# TELA
# ==========================================

tela = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Last Night on Earth")

LARGURA, ALTURA = tela.get_size()

relogio = pygame.time.Clock()

# ==========================================
# CORES
# ==========================================

VERMELHO = (190, 15, 35)
VINHO = (65, 5, 20)
BRANCO = (245, 240, 240)
VINHO_CLARO = (115, 15, 35)

# ==========================================
# FONTES
# ==========================================

titulo = pygame.font.SysFont("serif", 65, bold=True)
artista = pygame.font.SysFont("serif", 28)

fonte_original = pygame.font.SysFont("serif", 52)
fonte_traducao = pygame.font.SysFont("serif", 38)

# ==========================================
# LINHA DO TEMPO
# Formato: início, fim, original, tradução, símbolo
# ==========================================

musica = [

    (16, 20,
     "I text a postcard sent to you",
     "Eu mando uma mensagem de texto para um cartão postal enviado para você",
     "envelope"),

    (21, 24,
     "Did it go through?",
     "Isso passou?",
     "envelope"),

    (25, 31,
     "Sendin' all my love to you",
     "Enviando todo meu amor para você",
     None),

    (33, 37,
     "You are the moonlight of my life",
     "Você é o luar da minha vida",
     "lua"),

    (38, 40,
     "Every night",
     "Todas as noites",
     None),

    (41, 47,
     "Givin' all my love to you",
     "Dando todo meu amor para você",
     None),

    (48, 55,
     "My beatin' heart belongs to you",
     "Meu coração batendo pertence a você",
     "coracao"),

    (57, 64,
     "I walked for miles 'til I found you",
     "Eu andei por quilômetros até encontrar você",
     "estrada"),

    (64, 68,
     "I'm here to honour you",
     "Estou aqui para homenageá-lo",
     None),

    (68, 73,
     "If I lose everything in the fire",
     "Se eu perder tudo no fogo",
     "fogo"),

    (74, 79,
     "I'm sendin' all my love to you",
     "Estou enviando todo o meu amor para você",
     None),

    (92, 97,
     "With every breath that I am worth",
     "Com cada respiração que valho",
     None),

    (97, 100,
     "Here on Earth",
     "Aqui na Terra",
     "terra"),

    (101, 106,
     "I'm sendin' all my love to you",
     "Estou enviando todo o meu amor para você",
     None),

    (108, 113,
     "So if you dare to second-guess",
     "Então, se você se atreve a questionar",
     None),

    (113, 117,
     "You can rest",
     "Você pode descansar",
     None),

    (117, 122,
     "Assured that all my love's for you",
     "Garantido que todo meu amor é por você",
     "coracao"),

    (125, 131,
     "My beatin' heart belongs to you",
     "Meu coração batendo pertence a você",
     "coracao"),

    (132, 139,
     "I walked for miles 'til I found you",
     "Eu andei por quilômetros até encontrar você",
     "estrada"),

    (140, 143,
     "I'm here to honour you",
     "Estou aqui para homenageá-lo",
     None),

    (144, 148,
     "If I lose everything in the fire",
     "Se eu perder tudo no fogo",
     "fogo"),

    (149, 157,
     "I'm sendin' all my love to you",
     "Estou enviando todo o meu amor para você",
     None),

    (184, 191,
     "My beatin' heart belongs to you",
     "Meu coração batendo pertence a você",
     "coracao"),

    (192, 200,
     "I walked for miles 'til I found you",
     "Eu andei por quilômetros até encontrar você",
     "estrada"),

    (201, 204,
     "I'm here to honour you",
     "Estou aqui para homenageá-lo",
     None),

    (204, 209,
     "If I lose everything in the fire",
     "Se eu perder tudo no fogo",
     "fogo"),

    # FINAL PROVISÓRIO: ajustar quando confirmar o tempo
    (209, 215,
     "Did I ever make it through?",
     "Eu já consegui passar?",
     "envelope")
]


# ==========================================
# EVENTOS
# ==========================================

def verificar_eventos():
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()


# ==========================================
# QUEBRA DE TEXTO
# ==========================================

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


# ==========================================
# SÍMBOLOS VISUAIS
# ==========================================

def desenhar_simbolo(tipo, superficie):

    centro_x = 90
    centro_y = 65

    # CARTA / ENVELOPE
    if tipo == "envelope":

        pygame.draw.rect(
            superficie, VERMELHO,
            (35, 35, 110, 65), 3
        )

        pygame.draw.line(
            superficie, VERMELHO,
            (35, 35), (90, 78), 3
        )

        pygame.draw.line(
            superficie, VERMELHO,
            (145, 35), (90, 78), 3
        )

        pygame.draw.line(
            superficie, VERMELHO,
            (35, 100), (75, 68), 2
        )

        pygame.draw.line(
            superficie, VERMELHO,
            (145, 100), (105, 68), 2
        )

    # LUA
    elif tipo == "lua":

        pygame.draw.circle(
            superficie, VERMELHO,
            (85, 65), 42, 3
        )

        pygame.draw.circle(
            superficie, VINHO,
            (105, 48), 38
        )

        pygame.draw.circle(
            superficie, VERMELHO,
            (85, 65), 42, 2
        )

        pygame.draw.circle(
            superficie, BRANCO,
            (35, 25), 2
        )

        pygame.draw.circle(
            superficie, BRANCO,
            (145, 105), 2
        )

    # CORAÇÃO
    elif tipo == "coracao":

        pygame.draw.circle(
            superficie, VERMELHO,
            (68, 52), 25
        )

        pygame.draw.circle(
            superficie, VERMELHO,
            (112, 52), 25
        )

        pygame.draw.polygon(
            superficie, VERMELHO,
            [(44, 65), (136, 65), (90, 115)]
        )

    # ESTRADA
    elif tipo == "estrada":

        pygame.draw.polygon(
            superficie, VINHO_CLARO,
            [(65, 30), (115, 30), (155, 115), (25, 115)]
        )

        pygame.draw.line(
            superficie, BRANCO,
            (90, 40), (90, 58), 3
        )

        pygame.draw.line(
            superficie, BRANCO,
            (90, 70), (90, 85), 3
        )

        pygame.draw.line(
            superficie, BRANCO,
            (90, 98), (90, 108), 3
        )

    # FOGO
    elif tipo == "fogo":

        pygame.draw.polygon(
            superficie, VERMELHO,
            [
                (90, 15),
                (115, 52),
                (130, 75),
                (120, 105),
                (90, 120),
                (60, 105),
                (50, 75),
                (68, 50)
            ]
        )

        pygame.draw.polygon(
            superficie, BRANCO,
            [
                (90, 65),
                (105, 88),
                (90, 108),
                (75, 88)
            ]
        )

    # TERRA
    elif tipo == "terra":

        pygame.draw.circle(
            superficie, VERMELHO,
            (90, 65), 43, 3
        )

        pygame.draw.arc(
            superficie, BRANCO,
            (60, 38, 60, 55),
            0, math.pi * 1.5, 2
        )

        pygame.draw.arc(
            superficie, BRANCO,
            (65, 65, 55, 40),
            0, math.pi, 2
        )


# ==========================================
# DESENHAR LETRAS
# ==========================================

def desenhar_letras(original, traducao, opacidade):

    linhas_original = quebrar_texto(
        original, fonte_original, LARGURA - 70
    )

    linhas_traducao = quebrar_texto(
        traducao, fonte_traducao, LARGURA - 70
    )

    altura_original = (
        len(linhas_original) * fonte_original.get_linesize()
    )

    altura_traducao = (
        len(linhas_traducao) * fonte_traducao.get_linesize()
    )

    espacamento = 22

    altura_total = (
        altura_original + espacamento + altura_traducao
    )

    y = ALTURA // 2 - altura_total // 2 + 45

    for linha in linhas_original:

        texto = fonte_original.render(
            linha, True, VERMELHO
        )

        texto.set_alpha(opacidade)

        retangulo = texto.get_rect(
            center=(
                LARGURA // 2,
                y + fonte_original.get_linesize() // 2
            )
        )

        tela.blit(texto, retangulo)

        y += fonte_original.get_linesize()

    y += espacamento

    for linha in linhas_traducao:

        texto = fonte_traducao.render(
            linha, True, BRANCO
        )

        texto.set_alpha(opacidade)

        retangulo = texto.get_rect(
            center=(
                LARGURA // 2,
                y + fonte_traducao.get_linesize() // 2
            )
        )

        tela.blit(texto, retangulo)

        y += fonte_traducao.get_linesize()


# ==========================================
# TELA INICIAL
# ==========================================

def tela_inicial():

    aguardando = True

    while aguardando:

        verificar_eventos()

        tela.fill(VINHO)

        texto = titulo.render(
            "LAST NIGHT ON EARTH", True, VERMELHO
        )

        texto_artista = artista.render(
            "GREEN DAY", True, BRANCO
        )

        instrucoes = pygame.font.SysFont(
            "serif", 22
        ).render(
            "Pressione ESPAÇO quando iniciar a música",
            True, BRANCO
        )

        tela.blit(
            texto,
            texto.get_rect(
                center=(LARGURA // 2, ALTURA // 2 - 50)
            )
        )

        tela.blit(
            texto_artista,
            texto_artista.get_rect(
                center=(LARGURA // 2, ALTURA // 2 + 25)
            )
        )

        tela.blit(
            instrucoes,
            instrucoes.get_rect(
                center=(LARGURA // 2, ALTURA // 2 + 110)
            )
        )

        pygame.display.flip()

        for evento in pygame.event.get():

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

                if evento.key == pygame.K_SPACE:
                    aguardando = False

        relogio.tick(60)


# ==========================================
# EXECUÇÃO DA TIMELINE
# ==========================================

def executar_musica():

    inicio_reproducao = pygame.time.get_ticks()

    executando = True

    while executando:

        verificar_eventos()

        tempo_atual = (
            pygame.time.get_ticks() - inicio_reproducao
        ) / 1000

        tela.fill(VINHO)

        trecho_atual = None

        for inicio, fim, original, traducao, simbolo in musica:

            if inicio <= tempo_atual < fim:
                trecho_atual = (
                    inicio, fim, original, traducao, simbolo
                )
                break

        if trecho_atual:

            inicio, fim, original, traducao, simbolo = trecho_atual

            tempo_trecho = tempo_atual - inicio

            opacidade = min(
                255,
                int(tempo_trecho / 0.6 * 255)
            )

            # SÍMBOLO
            if simbolo:

                superficie_simbolo = pygame.Surface(
                    (180, 130), pygame.SRCALPHA
                )

                desenhar_simbolo(
                    simbolo, superficie_simbolo
                )

                superficie_simbolo.set_alpha(opacidade)

                tela.blit(
                    superficie_simbolo,
                    (
                        LARGURA // 2 - 90,
                        ALTURA // 2 - 230
                    )
                )

            # LETRA E TRADUÇÃO
            desenhar_letras(
                original,
                traducao,
                opacidade
            )

        pygame.display.flip()

        relogio.tick(60)


# ==========================================
# FINALIZAÇÃO
# ==========================================

tela_inicial()

executar_musica()

pygame.quit()
sys.exit()

    
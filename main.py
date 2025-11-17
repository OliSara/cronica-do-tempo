import pygame
from scripts.cenas import Menu, Partida

pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Crônicas do Tempo")
clock = pygame.time.Clock()

# Começa com o menu
cenas = {"menu": Menu(tela)}
cena_atual = "menu"

rodando = True
while rodando:
    eventos = pygame.event.get()
    for evento in eventos:
        if evento.type == pygame.QUIT:
            rodando = False

    proxima_cena = cenas[cena_atual].atualizar(eventos)

    # Se mudou de cena
    if proxima_cena != cena_atual:
        if proxima_cena == "menu":
            cenas["menu"] = Menu(tela)
            cena_atual = "menu"

        elif proxima_cena.startswith("fase_"):
            fase_id = int(proxima_cena.split("_")[1])
            cenas[proxima_cena] = Partida(tela, fase_id=fase_id)
            cena_atual = proxima_cena

        else:
            cena_atual = "menu"

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

import pygame

class Texto:
    def __init__(self, tela, texto, x, y, cor, tamanho):
        self.font = pygame.font.SysFont("Arial", tamanho)
        self.texto = texto
        self.cor = cor
        self.tela = tela
        self.x = x
        self.y = y

    def desenhar(self):
        render = self.font.render(self.texto, True, self.cor)
        self.tela.blit(render, (self.x, self.y))

class Botao:
    def __init__(self, tela, texto, x, y, largura, altura, cor_fundo, cor_texto):
        self.tela = tela
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = Texto(tela, texto, x+10, y+10, cor_texto, 25)
        self.cor_fundo = cor_fundo

    def desenhar(self):
        pygame.draw.rect(self.tela, self.cor_fundo, self.rect)
        self.texto.desenhar()

    def get_click(self, eventos):
        for evento in eventos:
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if self.rect.collidepoint(evento.pos):
                    return True
        return False

import pygame

class Jogador:
    def __init__(self, tela, x, y):
        self.tela = tela
        self.x = x
        self.y = y
        self.velocidade = 5
        self.sprite = pygame.Surface((40,40))
        self.sprite.fill((255,255,0))  # quadrado amarelo como placeholder

    def atualizar(self):
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            self.x -= self.velocidade
        if teclas[pygame.K_RIGHT]:
            self.x += self.velocidade
        if teclas[pygame.K_UP]:
            self.y -= self.velocidade
        if teclas[pygame.K_DOWN]:
            self.y += self.velocidade

    def desenhar(self):
        self.tela.blit(self.sprite, (self.x, self.y))

    def getRect(self):
        return self.sprite.get_rect(topleft=(self.x, self.y))

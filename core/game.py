import pygame
from core.settings import *
from entities.personaje import Personaje
from graphics.spritesheet import load_spritesheet


class Game:
    def __init__(self):
        pygame.init()
        self.ventana = pygame.display.set_mode((ANCHO, ALTO))
        pygame.display.set_caption("Test SpriteSheet")
        self.reloj = pygame.time.Clock()
        self.run = True

        animaciones = load_spritesheet(
            "assets/imagenes/characteres/prota/Walking_KG_1.png",
            num_frames=7,
            scale=1,
        )

        self.jugador = Personaje(350, 300, animaciones)

        self.mov = {
            "up": False,
            "down": False,
            "left": False,
            "right": False,
        }

    def input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.run = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    self.mov["left"] = True
                if event.key == pygame.K_d:
                    self.mov["right"] = True
                if event.key == pygame.K_w:
                    self.mov["up"] = True
                if event.key == pygame.K_s:
                    self.mov["down"] = True

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a:
                    self.mov["left"] = False
                if event.key == pygame.K_d:
                    self.mov["right"] = False
                if event.key == pygame.K_w:
                    self.mov["up"] = False
                if event.key == pygame.K_s:
                    self.mov["down"] = False

    def update(self):
        dx = dy = 0

        if self.mov["left"]:
            dx = -5
        if self.mov["right"]:
            dx = 5
        if self.mov["up"]:
            dy = -5
        if self.mov["down"]:
            dy = 5

        self.jugador.move(dx, dy)
        self.jugador.update(dx != 0 or dy != 0)

    def draw(self):
        self.ventana.fill(COLOR_FONDO)
        self.jugador.Drawn(self.ventana)
        pygame.display.update()

    def loop(self):
        while self.run:
            self.reloj.tick(FPS)
            self.input()
            self.update()
            self.draw()

        pygame.quit()

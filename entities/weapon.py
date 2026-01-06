import pygame


class Weapon:
    def __init__(self, imagen) -> None:
        self.imagen_original = imagen
        self.angulo = 0
        self.imagen = pygame.transform.rotate(self.imagen_original, self.angulo)
        self.forma = self.imagen.get_rect()

    def update(self, personaje):
        self.forma.center = personaje.forma.center

    def Drawn(self, interfaz):
        interfaz.blit(self.imagen, self.forma)

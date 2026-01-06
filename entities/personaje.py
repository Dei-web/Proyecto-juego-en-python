import pygame


class Personaje:
    def __init__(self, x, y, animaciones):
        self.flip = False
        self.animaciones = animaciones
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        self.imagen = animaciones[self.frame_index]
        self.forma = self.imagen.get_rect(center=(x, y))

    def Drawn(self, interface):
        imagen_flip = pygame.transform.flip(self.imagen, self.flip, False)
        interface.blit(imagen_flip, self.forma)

    def move(self, mx, my):
        if mx < 0:
            self.flip = True
        elif mx > 0:
            self.flip = False

        self.forma.x += mx
        self.forma.y += my

    def update(self, moving):
        cooldown = 100
        tiempo_actual = pygame.time.get_ticks()

        if moving:
            if tiempo_actual - self.update_time >= cooldown:
                self.update_time = tiempo_actual
                self.frame_index += 1

                if self.frame_index >= len(self.animaciones):
                    self.frame_index = 0
        else:
            self.frame_index = min(self.frame_index, 1)  # pyright: ignore

        self.imagen = self.animaciones[self.frame_index]

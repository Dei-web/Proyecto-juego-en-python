import pygame


def escalar_imagen(imagen, escala):
    w, h = imagen.get_size()
    return pygame.transform.scale(imagen, (w * escala, h * escala))

import pygame
from utils.imagen_utils import escalar_imagen


def cargar_spritesheet(ruta, num_frames, escala=1):
    sheet = pygame.image.load(ruta).convert_alpha()

    frame_width = sheet.get_width() // num_frames
    frame_height = sheet.get_height()

    frames = []
    for i in range(num_frames):
        frame = sheet.subsurface(
            pygame.Rect(i * frame_width, 0, frame_width, frame_height)
        )
        frame = escalar_imagen(frame, escala)
        frames.append(frame)

    return frames

import pygame


def load_spritesheet(path, num_frames, scale=1):
    sheet = pygame.image.load(path).convert_alpha()

    frame_width = sheet.get_width() // num_frames
    frame_height = sheet.get_height()

    frames = []

    for i in range(num_frames):
        frame = sheet.subsurface(
            pygame.Rect(i * frame_width, 0, frame_width, frame_height)
        )

        if scale != 1:
            frame = pygame.transform.scale(
                frame, (frame_width * scale, frame_height * scale)
            )

        frames.append(frame)

    return frames

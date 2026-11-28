"""Play ulala.wav. Used by a Claude Code Stop hook, so we hear when Claude finishes."""
from pathlib import Path

import pygame

SOUND = Path(__file__).parent / "ulala.wav"

pygame.mixer.init()
pygame.mixer.Sound(SOUND).play()
while pygame.mixer.get_busy():  # wait until the sound has finished
    pygame.time.wait(100)

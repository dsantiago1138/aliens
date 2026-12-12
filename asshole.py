import pygame
import random
from pygame.sprite import Sprite

class Asshole(Sprite):

    self.dickheads = ['images/trump1.jpg', 'images/trump2.jpg', 'images/trump3.jpg', 'images/trump4.jpg']

    def __init__(self, ai_game):
        # initialize asshole and set starting position

        super().__init__()
        self.screen = ai_game.screen

        # load asshole, set asshole rect

        self.image = pygame.image.load(self.dickheads[random.randint(0, len(self.dickheads))])
        self.rect = self.image.get_rect()

import pygame
from settings import Settings

class Ship:

    def __init__(self, ai_game):

        self.settings = ai_game.settings
        # initialeze fred and set his starting position
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # load fred and get rect
        self.image = pygame.image.load('images/fred.jpg')
        self.faces = ['images/fred2.jpg', 'images/fred3.jpg', 'images/fred4.jpg', 'images/fred5.jpg']
        self.rect = self.image.get_rect()
        self.speed = self.settings.ship_speed

        # start fred at bottom of screen
        self.rect.midbottom = self.screen_rect.midbottom

        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.rect.x += self.speed
        if self.moving_left and self.rect.left > 0:
            self.rect.x -= self.speed
        if self.moving_up and self.rect.top > 0:
            self.rect.y -= self.speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.rect.y += self.speed


    def blitme(self):
        "draw fred at current location"
        self.screen.blit(self.image, self.rect)

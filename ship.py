import pygame

class Ship:

    def __init__(self, ai_game):
        # initialeze fred and set his starting position
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # load fred and get rect
        self.image = pygame.image.load('images/fred.jpg')
        self.rect = self.image.get_rect()

        # start fred at bottom of screen
        self.rect.midbottom = self.screen_rect.midbottom

        self.moving_right = False
        self.moving_left = False

    def update(self):
        if self.moving_right:
            self.rect.x += 10
        elif self.moving_left:
            self.rect.x -= 10


    def blitme(self):
        "draw fred at current location"
        self.screen.blit(self.image, self.rect)

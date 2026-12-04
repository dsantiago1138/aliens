import pygame
from pygame.sprite import Sprite
from pygame.math import Vector2

class Bullet(Sprite):

    def __init__(self, ai_game, direction):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color
        self.radius = self.settings.bullet_radius
        
        diameter = self.radius * 2
        self.image = pygame.Surface((diameter, diameter), pygame.SRCALPHA)
        pygame.draw.circle(self.image, self.color, (self.radius, self.radius), self.radius)
        

        self.rect = self.image.get_rect()
        self.rect.center = ai_game.ship.rect.center # set bullet starting position at center
        self.pos = Vector2(self.rect.topleft)

        directions = {
            "right": Vector2(1, 0),
            "left": Vector2(-1, 0),
            "up": Vector2(0, -1),
            "down": Vector2(0, 1),
        }

        self.velocity = directions[direction] * self.settings.bullet_speed
        
    
    def update(self):
        # - y is up, + y is down, - x is left, + x is right
        self.pos += self.velocity
        self.rect.topleft = (round(self.pos.x), round(self.pos.y))

        if (
            self.rect.right < 0
            or self.rect.left > self.settings.screen_width
            or self.rect.bottom < 0
            or self.rect.top > self.settings.screen_height
        ):

            self.kill()


    def draw_bullet(self):
        self.screen.blit(self.image, self.rect)
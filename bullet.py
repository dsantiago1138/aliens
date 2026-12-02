import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullet_color
        self.game = ai_game

        self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height) # change this line to image? penis!
        self.rect.midtop = ai_game.ship.rect.midtop # set bullet starting position

        self.y = float(self.rect.y)
        self.x = float(self.rect.x)
        
        
    
    def update(self):
        # - y is up, + y is down, - x is left, + x is right
        match self.game.shot_direction:
            case "right":
                self.x += self.settings.bullet_speed
            case "left":
                self.x -= self.settings.bullet_speed 
            case "up":
                self.y -= self.settings.bullet_speed
            case "down":
                self.y += self.settings.bullet_speed
        self.rect.y = self.y
        self.rect.x = self.x 
    

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)
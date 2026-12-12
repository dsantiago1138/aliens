import sys
import pygame
import time
import random
from settings import Settings
from ship import Ship
from bullet import Bullet
from asshole import Asshole


class AlienInvasion:
    # manage game assets and behavior

    def __init__(self):
        # initialize and create resources

        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width 
        self.settings.screen_height = self.screen.get_rect().height 
        pygame.display.set_caption("ALIENS!!!")
        self.clock = pygame.time.Clock()
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.assholes = pygame.sprite.Group()

        self._create_fleet()
        
    
    def run_game(self):
        # start main loop

        while True:
            self._check_events()
            self.ship.update()
            self.bullets.update()
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    self._check_keydown(event)
                elif event.type == pygame.KEYUP:
                    self._check_keyup(event)
        
    def _check_keydown(self, event):
        if event.key == pygame.K_d:
            self.ship.moving_right = True
        elif event.key == pygame.K_a:
            self.ship.moving_left = True
        elif event.key == pygame.K_w:
            self.ship.moving_up = True
        elif event.key == pygame.K_s:
            self.ship.moving_down = True
        elif event.key == pygame.K_RIGHT:
            self._fire_bullet("right")
        elif event.key == pygame.K_LEFT:
            self._fire_bullet("left")
        elif event.key == pygame.K_UP:
            self._fire_bullet("up")
        elif event.key == pygame.K_DOWN:
            self._fire_bullet("down")


    def _check_keyup(self, event):
        if event.key == pygame.K_UP or event.key == pygame.K_DOWN or event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
            self.ship.image = self.ship.image = pygame.image.load('images/fred.jpg')
        if event.key == pygame.K_d:
            self.ship.moving_right = False
        elif event.key == pygame.K_a:
            self.ship.moving_left = False
        elif event.key == pygame.K_w:
            self.ship.moving_up = False
        elif event.key == pygame.K_s:
            self.ship.moving_down = False
        elif event.key == pygame.K_ESCAPE: 
            sys.exit()
    
    
    def _fire_bullet(self, direction):
        if len(self.bullets) < self.settings.bullets_max:
            new_bullet = Bullet(self, direction)
            self.bullets.add(new_bullet)
            self.ship.image = pygame.image.load(self.ship.faces[random.randint(0, len(self.ship.faces) - 1)])

    def _create_fleet(self):
        # create a bunch of fucking assholes

        asshole = Asshole(self)
        asshole_width = asshole.rect.width

        current_x = asshole_width
        while current_x < (self.settings.screen_width - 2 * asshole_width / 2):
            new_asshole = Asshole(self)
       
            new_asshole_x = current_x 
            new_asshole.rect.x = current_x 
            self.assholes.add(new_asshole)
            current_x += 2 * asshole_width / 1.8
        time.sleep(2)
            
        


    def _update_screen(self):
        self.screen.fill(self.settings.bgcolor)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.assholes.draw(self.screen)

        pygame.display.flip()



if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()






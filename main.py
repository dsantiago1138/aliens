import sys
import pygame
from settings import Settings
from ship import Ship
from bullet import Bullet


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
        self.shot_direction = ""
        self.bullets = pygame.sprite.Group()
        
    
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
            self.shot_direction = "right"
            self._fire_bullet()
        elif event.key == pygame.K_LEFT:
            self.shot_direction = "left"
            self._fire_bullet()
        elif event.key == pygame.K_UP:
            self.shot_direction = "up"
            self._fire_bullet()
        elif event.key == pygame.K_DOWN:
            self.shot_direction = "down"
            self._fire_bullet()


    def _check_keyup(self, event):
        if event.key == pygame.K_d:
            self.ship.moving_right = False
        elif event.key == pygame.K_a:
            self.ship.moving_left = False
        elif event.key == pygame.K_w:
            self.ship.moving_up = False
        elif event.key == pygame.K_s:
            self.ship.moving_down = False
        elif event.key == pygame.K_q: # how to exit on escape?
            sys.exit()
    
    
    def _fire_bullet(self):
        new_bullet = Bullet(self)
        self.bullets.add(new_bullet)

    def _update_screen(self):
        self.screen.fill(self.settings.bgcolor)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()

        pygame.display.flip()



if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()






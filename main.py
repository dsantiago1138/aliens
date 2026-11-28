import sys
import pygame
from settings import Settings
from ship import Ship


class AlienInvasion:
    # manage game assets and behavior

    def __init__(self):
        # initialize and create resources

        pygame.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("ALIENS!!!")
        self.clock = pygame.time.Clock()
        self.ship = Ship(self)
        
    
    def run_game(self):
        # start main loop

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()

            self.screen.fill(self.settings.bgcolor)
            self.ship.blitme()
            pygame.display.flip()
            self.clock.tick(60)

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()






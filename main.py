import pygame
from logger import log_state
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player

def main():
    print("Starting Asteroids with pygame version: VERSION")
    print("Screen width: 1280")
    print("Screen height: 720")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    player1 = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    while(True):
        log_state()
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                return
        
        dt = clock.tick(60)/1000
        player1.update(dt)
        
        screen.fill("black")
        player1.draw(screen)
        pygame.display.flip()

if __name__ == "__main__":
    main()

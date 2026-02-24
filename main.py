import pygame
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot
import sys


def main():
    print("Starting Asteroids with pygame version: VERSION")
    print("Screen width: 1280")
    print("Screen height: 720")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)

    player1 = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    
    Asteroid.containers = (asteroids, updatable, drawable)
    
    AsteroidField.containers = (updatable)

    Afield = AsteroidField()

    Shot.containers = (shots, updatable, drawable)

    while(True):
        log_state()
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                return
        
        dt = clock.tick(60)/1000
        updatable.update(dt)
        
        for asteroi in asteroids:
            playerCrash = asteroi.collides_with(player1)
            if playerCrash == True:
                log_event("player_hit")
                print("Game Over")
                sys.exit()
            for shot in shots:
                shotHit = asteroi.collides_with(shot)
                if shotHit == True:
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(asteroi)
                    pygame.sprite.Sprite.kill(shot)
            

        screen.fill("black")
        for someShitToDraw in drawable:
            someShitToDraw.draw(screen)
        pygame.display.flip()


if __name__ == "__main__":
    main()

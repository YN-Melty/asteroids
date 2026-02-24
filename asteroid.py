from circleshape import CircleShape
import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
     


    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position, self.radius, LINE_WIDTH)

    def update(self,dt):
        self.position += (self.velocity * dt)

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        randAngle = random.uniform(20,50)
        vector1 = self.velocity.rotate(randAngle)
        vector2 = self.velocity.rotate(-randAngle)
        self.radius -= ASTEROID_MIN_RADIUS
        newAs1 = Asteroid(self.position.x, self.position.y, self.radius)
        newAs2 = Asteroid(self.position.x, self.position.y, self.radius)
        newAs1.velocity = vector1*1.2
        newAs2.velocity = vector2*1.2      

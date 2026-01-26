import random
import pygame
from constants import LINE_WIDTH
from circleshape import CircleShape
from logger import log_event
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # Logic to split the asteroid into smaller pieces
        self.kill()
        # You can create smaller asteroids here and add them to the appropriate groups
        if self.radius <= ASTEROID_MIN_RADIUS:
            return  # Do not split if the asteroid is too small
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            child1 = self.velocity.rotate(random_angle) 
            child2 = self.velocity.rotate(-random_angle)
            
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid1.velocity = child1 * 1.2
            asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid2.velocity = child2 * 1.2
            
            

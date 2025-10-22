import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
import random as rand


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "red", (int(self.position.x), int(self.position.y)), self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def alter_velocity(self, angle, velocity):
        self.velocity = velocity.rotate(angle)

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        angle = rand.uniform(30, 50)
        print(angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.alter_velocity(angle, self.velocity * 1.2)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.alter_velocity(angle, self.velocity * 1.2)

import pygame
import math


class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        pass

    def update(self, dt):
        pass

    def collide(self, other):
        x = (self.position.x - other.position.x) ** 2
        y = (self.position.y - other.position.y) ** 2
        collision_radius = other.radius + self.radius
        return math.sqrt(x + y) < collision_radius

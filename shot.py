import pygame

from circleshape import CircleShape
from constants import PLAYER_SHOT_SPEED, PLAYER_SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x, y, radius, rotation):
        super().__init__(x, y, PLAYER_SHOT_RADIUS)

        self.velocity = PLAYER_SHOT_SPEED
        self.radius = radius
        self.rotation = rotation

    def draw(self, screen):
        pygame.draw.circle(screen, "orange", (int(self.position.x), int(self.position.y)), self.radius, 2)

    def update(self, dt):
        self.position += pygame.Vector2(0, PLAYER_SHOT_SPEED * dt).rotate(self.rotation)

    @staticmethod
    def spawn(position, rotation):
        shot = Shot(position.x, position.y, PLAYER_SHOT_RADIUS, rotation)

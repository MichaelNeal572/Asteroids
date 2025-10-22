import pygame
from constants import *
from circleshape import CircleShape
from shot import Shot


class Player(CircleShape):
    shot_charge = 0

    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.radius = PLAYER_RADIUS
        self.position = pygame.Vector2(x, y)
        self.trigger = False

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)
        pygame.draw.polygon(screen, "white", self.wrap_triangle_1(), 2)
        pygame.draw.polygon(screen, "white", self.wrap_triangle_2(), 2)
        pygame.draw.polygon(screen, "white", self.wrap_triangle_3(), 2)
        pygame.draw.polygon(screen, "white", self.wrap_triangle_4(), 2)
        # pygame.draw.circle(screen, "green", (int(self.position.x), int(self.position.y)), self.radius, 1)

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right

        return [a, b, c]

    def wrap_triangle_1(self):
        a, b, c = self.triangle()

        a.x += SCREEN_WIDTH
        b.x += SCREEN_WIDTH
        c.x += SCREEN_WIDTH

        return [a, b, c]

    def wrap_triangle_2(self):
        a, b, c = self.triangle()

        a.x -= SCREEN_WIDTH
        b.x -= SCREEN_WIDTH
        c.x -= SCREEN_WIDTH

        return [a, b, c]

    def wrap_triangle_3(self):
        a, b, c = self.triangle()

        a.y += SCREEN_HEIGHT
        b.y += SCREEN_HEIGHT
        c.y += SCREEN_HEIGHT

        return [a, b, c]

    def wrap_triangle_4(self):
        a, b, c = self.triangle()

        a.y -= SCREEN_HEIGHT
        b.y -= SCREEN_HEIGHT
        c.y -= SCREEN_HEIGHT

        return [a, b, c]

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.shot_charge += dt
        print(self.shot_charge)

        if keys[pygame.K_LEFT]:
            self.rotate(-dt)
        if keys[pygame.K_RIGHT]:
            self.rotate(dt)
        if keys[pygame.K_UP]:
            self.move(dt)
        if keys[pygame.K_DOWN]:
            self.move(-dt)

        keys = pygame.key.get_pressed()

        if keys[pygame.K_SPACE]:
            if not self.trigger and self.shot_charge > PLAYER_SHOT_CD:
                self.trigger = True
                Shot.spawn(self.position, self.rotation)
                self.shot_charge = 0
        if not keys[pygame.K_SPACE]:
            self.trigger = False

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        self.position += pygame.Vector2(0, PLAYER_SPEED * dt).rotate(self.rotation)
        self.position.x %= SCREEN_WIDTH
        self.position.y %= SCREEN_HEIGHT

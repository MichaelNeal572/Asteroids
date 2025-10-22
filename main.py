import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (updatable, drawable, asteroids)
    Shot.containers = (updatable, drawable, shots)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    asteroid_field.spawn(30, pygame.Vector2(100, 100), pygame.Vector2(50, 0))
    asteroid_field.spawn(30, pygame.Vector2(100, 100), pygame.Vector2(50, 0))
    asteroid_field.spawn(30, pygame.Vector2(100, 100), pygame.Vector2(50, 0))
    asteroid_field.spawn(30, pygame.Vector2(100, 100), pygame.Vector2(50, 0))
    asteroid_field.spawn(30, pygame.Vector2(100, 100), pygame.Vector2(50, 0))
    asteroid_field.spawn(30, pygame.Vector2(100, 100), pygame.Vector2(50, 0))

    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0
    cont = True
    while (cont):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                cont = False
                return

        updatable.update(dt)

        screen.fill("darkgreen")

        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

        dt = clock.tick(60) / 1000

        for asteroid in asteroids:
            if asteroid.collide(player):
                print("Game Over!")
                cont = False

        for shot in shots:
            for asteroid in asteroids:
                if shot.collide(asteroid):
                    shot.kill()
                    asteroid.kill()
                    asteroid.split()

if __name__ == "__main__":
    main()

# Challenges from boot.dev
# Add a scoring system
# Implement multiple lives and respawning
# Add an explosion effect for the asteroids
# Add acceleration to the player movement
# Make the objects wrap around the screen instead of disappearing
# Add a background image
# Create different weapon types
# Make the asteroids lumpy instead of perfectly round
# Make the ship have a triangular hit box instead of a circular one
# Add a shield power-up
# Add a speed power-up
# Add bombs that can be dropped

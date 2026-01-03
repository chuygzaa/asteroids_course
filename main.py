import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, ASTEROID_MIN_RADIUS,ASTEROID_KINDS,ASTEROID_SPAWN_RATE_SECONDS,ASTEROID_MAX_RADIUS
from logger import log_state,log_event
from player import *
from asteroid import *
from asteroidfield import AsteroidField
import sys
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    c=pygame.time.Clock()
    dt=0

    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    asteroids=pygame.sprite.Group()
    shots=pygame.sprite.Group()
    Player.containers=(updatable, drawable)
    Asteroid.containers=(asteroids,updatable,drawable)
    Shot.containers=(shots,updatable,drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    AsteroidField.containers=(updatable,)
    field=AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        dt=c.tick(60)/1000
        for obj in updatable:
            obj.update(dt)
        for obj in asteroids:
            if player.collides_with(obj)==True:
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
        for obj in asteroids:
            for shot in shots:
                if obj.collides_with(shot)==True:
                    log_event("asteroid_split")
                    obj.split()
                    shot.kill()
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()


if __name__ == "__main__":
    main()

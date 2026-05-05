import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape #to enable access to collides_with
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    fps_clock = pygame.time.Clock()
    dt = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = Player(x, y) # instantiate a Player object
    asteroid_field = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get(): # Input (events are handled here)
            if event.type == pygame.QUIT:
                return
        updatable.update(dt) # this checks for updates to everything in the updatable group
        for asteroid in asteroids:
            if asteroid.collides_with(player): #what to do when asteroid collides with player
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill() # for future, should shot disappear before asteroid disappears?
                    asteroid.split()
        screen.fill("black") #this is the start of drawing (rendering)
        for object in drawable: # this loops over each object in the drawable group and calls draw() on each
            object.draw(screen)
        pygame.display.flip()
        dt = fps_clock.tick(60)/1000

    


    

if __name__ == "__main__":
    main()

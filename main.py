import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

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
    player = Player(x, y) # instantiate a Player object

    while True:
        log_state()
        for event in pygame.event.get(): # Input (events are handled here)
            if event.type == pygame.QUIT:
                return
        player.update(dt) # this checks for updates to the player's position
        screen.fill("black") #this is the start of drawing (rendering)
        player.draw(screen)
        pygame.display.flip()
        fps_clock.tick(60)
        dt = fps_clock.tick(60)/1000

    


    

if __name__ == "__main__":
    main()

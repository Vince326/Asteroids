import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    #Initialize's the pygame display
    pygame.init()

    print("Starting Asteroids with pygame version: {pygame.version.ver}")

    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    clock = pygame.time.Clock()

    #Set's instance of a GUI window.
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    dt = 0



    #Instance of the player created
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
        #updates the player position
        player.update(dt)
        # draws the player
        player.draw(screen)
        #flips the screen
        pygame.display.flip()

        dt = clock.tick(60) / 1000

    
        
    


if __name__ == "__main__":
    main()

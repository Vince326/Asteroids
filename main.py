import pygame
from asteroid import Asteroid
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
import sys
from shot import Shot

def main():
    #Initialize's the pygame display
    pygame.init()

     #Set's instance of a GUI window.
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0


    print("Starting Asteroids with pygame version: {pygame.version.ver}")

    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


   

    #Create a container with groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)

    #Instance of the player created
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    #create asteroid group
    asteroids = pygame.sprite.Group()

    #create shots group and container
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")

        #updates the player position
        updatable.update(dt)

        #check for collisions
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        #Checks if any shots hit an asteroid
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    #removes both the shot and splits the asteroid from all groups when hit
                    asteroid.split()
                    shot.kill()

        # draws the player
        for obj in drawable:
            obj.draw(screen)
        #flips the screen
        pygame.display.flip()

        dt = clock.tick(60) / 1000

    
        
    


if __name__ == "__main__":
    main()

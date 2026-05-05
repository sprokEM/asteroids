import pygame # because draw method uses it
from circleshape import CircleShape # because Player class uses this
from constants import PLAYER_RADIUS, LINE_WIDTH, SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, SHOT_RADIUS, PLAYER_SHOOT_COOLDOWN_SECONDS
from shot import Shot

class Player(CircleShape): #The Player is a specialized type of CircleShape.
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0 # self prefix makes rotation into an attribute that can be accessed by other methods later
        self.shot_cooldown_timer = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
    
    def rotate(self, dt): # returns a new vector, does not modify the original
        self.rotation += (PLAYER_TURN_SPEED * dt)
    
    def update(self, dt):
        self.shot_cooldown_timer -= dt

        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        
        if keys[pygame.K_SPACE]:
            self.shoot()
    
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1) # draws unit vector pointing straight down from (0, 0) to (0, 1)
        rotated_vector = unit_vector.rotate(self.rotation) # rotates vector by player's rotation
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt # calculates the distance player should move, and sets as vector
        self.position += rotated_with_speed_vector # adds vector to player's position to move player

    def shoot(self):
        while self.shot_cooldown_timer > 0:
            return # prevent player from shooting by exiting function early
        self.shot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position[0], self.position[1], SHOT_RADIUS) # create new Shot at current position of player
        # this section sets shot's .velocity attribute
        shot_vector = pygame.Vector2(0,1) # creates a shot_vector
        rotated_shot_vector = shot_vector.rotate(self.rotation) # rotates shot_vector to direction player is facing
        rotated_shot_with_speed_vector = rotated_shot_vector * PLAYER_SHOOT_SPEED # scales up vector movement by multiplying with player's shoot speed to make rotated shot vector move faster
        shot.velocity += rotated_shot_with_speed_vector # this is the shot's .velocity attribute


    
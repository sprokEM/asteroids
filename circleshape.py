import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass
    
    def collides_with(self, other): # takes another circle shape, returns True or False
        distance_between = self.position.distance_to(other.position) # calculates the distance between self and other
        return distance_between <= self.radius + other.radius # compares distance between to sum of radii, returns True if distance is less than or equal to

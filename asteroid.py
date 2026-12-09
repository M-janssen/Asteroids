from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, pos_x: float, pos_y: float, radius: float) -> None:
        super().__init__(pos_x, pos_y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        velocity_asteroid1, velocity_asteroid2 = self.velocity.rotate(new_angle), self.velocity.rotate(-new_angle)
        asteroid1, asteroid2 = Asteroid(self.position.x, self.position.y, new_radius), Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = velocity_asteroid1 * 1.2
        asteroid2.velocity = velocity_asteroid2 * 1.2
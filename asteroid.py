import pygame
import random

from logger import log_event
from circleshape import CircleShape
from constants import *


class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)
		self.radius = radius

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt

	def split(self):
		pygame.sprite.Sprite.kill(self)
		if self.radius < ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")
			new_radius = self.radius - ASTEROID_MIN_RADIUS
			random_angle = random.uniform(20, 50)

			asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
			asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

			asteroid1.velocity = pygame.math.Vector2.rotate(self.velocity, random_angle) * 1.2
			asteroid2.velocity = pygame.math.Vector2.rotate(self.velocity, -random_angle) * 1.2

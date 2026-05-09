
import random
import pygame
from game_object import GameObject
class Fruit(GameObject):
    def __init__(self, image, value_x, value_y):
        super().__init__(image, value_x, value_y)
    def update(self, WINDOW_WIDTH, WINDOW_HEIGHT):
        self.value_x = random.randint(0, WINDOW_WIDTH - self.image.get_width())
        self.value_y = random.randint(0, WINDOW_HEIGHT - self.image.get_height())
        
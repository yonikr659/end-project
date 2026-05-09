
import pygame

class GameObject:
    def __init__(self, image, value_x, value_y):
        self.image = image
        self.value_x = value_x
        self.value_y = value_y
    def draw(self, screen):
        screen.blit(self.image, (self.value_x, self.value_y))
    

        
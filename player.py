
import pygame
from game_object import GameObject

class Player(GameObject):
    def __init__(self, image, value_x, value_y):
        super().__init__(image, value_x, value_y)
    def update(self, WINDOW_WIDTH, WINDOW_HEIGHT):
        pos = pygame.mouse.get_pos()
        self.value_x = pos[0]
        self.value_y = pos[1]
    
        if self.value_x + self.image.get_width() >= WINDOW_WIDTH:
            self.value_x = WINDOW_WIDTH - self.image.get_width()
        if self.value_x <= 0:
            self.value_x = 0
        
    
        if self.value_y + self.image.get_height() >= WINDOW_HEIGHT:
            self.value_y = WINDOW_HEIGHT - self.image.get_height()
        if self.value_y <= 0:
            self.value_y = 0
        



import pygame
import random
from player import Player
from fruit import Fruit
WINDOW_WIDTH = 720
WINDOW_HEIGHT = 720
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
IMAGE = 'Gemini_Generated.png'
PLAYERֹֹ_IMAGE = 'Gemini_Generat.png'
APPLE_IMAGE = 'apple.png'
ORANGE_IMAGE = 'orange.png'
BOOM_IMAGE = 'boom.png'
MELON_IMAGE = 'melon.png'
HEART_IMAGE = 'heart.png'
LEFT = 1
SCROLL = 2
RIGHT = 3
finish = False
game_over = False
pygame.init()
pygame.mouse.set_visible(False);
size = (WINDOW_WIDTH, WINDOW_HEIGHT)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("game")
clock = pygame.time.Clock()
music = pygame.mixer.music.load('music.mp3')
pygame.mixer.music.play(-1)  
music = True
#הוספתי תמונה
img = pygame.image.load(IMAGE)
player_image = pygame.image.load(PLAYERֹֹ_IMAGE).convert()
player_image.set_colorkey(BLACK)
apple_image = pygame.image.load(APPLE_IMAGE).convert()
apple_image.set_colorkey(BLACK)
orange_image = pygame.image.load(ORANGE_IMAGE).convert()
orange_image.set_colorkey(BLACK)
boom_image = pygame.image.load(BOOM_IMAGE).convert()
boom_image.set_colorkey(BLACK)
melon_image = pygame.image.load(MELON_IMAGE).convert()
melon_image.set_colorkey(BLACK)
heart_image = pygame.image.load(HEART_IMAGE).convert()
heart_image.set_colorkey(BLACK)
item = [apple_image, orange_image, boom_image, melon_image]
frames = item
font = pygame.font.SysFont('Arial', 30)
font_x = 10
font_y = 10
score = 0
live = 3
boom_timer = 0
player = Player(player_image, 350, 350)
fruit = Fruit(random.choice(item), 30, 370)
current_frame = 0
frame_counter = 0
while not finish:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            finish = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                if music == True:
                    pygame.mixer.music.pause()  
                    music = False
                else:
                    pygame.mixer.music.unpause()  
                    music = True
    
    fonter = font.render(f"score: {score}", True, BLACK)
    player_rect = player_image.get_rect(topleft=(player.value_x, player.value_y))
    fruit_rect = fruit.image.get_rect(topleft=(fruit.value_x, fruit.value_y))
    player.update(WINDOW_WIDTH, WINDOW_HEIGHT)
    
    if fruit.image == boom_image:
        if pygame.time.get_ticks() - boom_timer > 3000:
            fruit.update(WINDOW_WIDTH, WINDOW_HEIGHT)
            fruit.image = random.choice(item)
            if fruit.image == boom_image:  
                boom_timer = pygame.time.get_ticks()
    if player_rect.colliderect(fruit_rect):
        if fruit.image == boom_image:
            live -= 1
            if live == 0:
                game_over = True
                screen.fill(BLACK)
                over_game = font.render(f"Game Over! Score: {score}", True, RED)
                screen.blit(over_game, (200, 350))
                pygame.display.flip()
                pygame.time.wait(3000)  
                finish = True
        else:
            score += 1
        fruit.image = random.choice(item)
        if fruit.image == boom_image:
             boom_timer = pygame.time.get_ticks()
        fruit.update(WINDOW_WIDTH, WINDOW_HEIGHT)
       
  
    screen.fill(WHITE)
    screen.blit(img, (0, 0))
    player.draw(screen)
    fruit.draw(screen)
    screen.blit(fonter, (font_x, font_y))
    frame_counter += 1
    if frame_counter % 10 == 0:  
        current_frame = (current_frame + 1) % len(frames)
    screen.blit(frames[current_frame], (600, 600))  
    for i in range(live):
        screen.blit(heart_image, (10 + i * 100, 50))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
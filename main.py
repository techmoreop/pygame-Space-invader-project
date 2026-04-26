import math
import random
import pygame
screen_width = 800
screen_height = 500
player_start_x = 370
player_start_y = 380
enemy_start_y_min = 50
enemy_start_y_max = 150
enemy_speed_x = 4
enemy_speed_y = 40
bullet_speed_y =  10
collision_distance = 27
pygame.init()
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption('Space invader woooooo.....')
icon = pygame.image.load('images.jpeg')
pygame.display.set_icon(icon)
playerimg = pygame.image.load('rocketship.gif')
playerx = player_start_x
playery = player_start_y
playerx_change = 0
enemyimg = []
enemyx = []
enemyy = []
enemyx_change = []
enemyy_change - []
num_of_enemies = 6

for i in range(num_of_enemies):
  enemyimg.appened(pygame.image.load('pngtree-illustration-of-covid-19-artwork-png-image_2182236.jpg'))
  enemyx.appened(random.randint(0,screen_width -64))
  enemyy.appened(random.randint(enemy_start_y_min, enemy_start_y_max))
  enemyx_change.appened(enemy_speed_x)
  enemyy_change.appened(enemy_speed_y)
  
bulletimg = pygame.image.load('images (1).jpeg')
bulletx = 0
bullety = player_start_y 
bulletx_speed = 0
bullety_speed = bullet_speed_y

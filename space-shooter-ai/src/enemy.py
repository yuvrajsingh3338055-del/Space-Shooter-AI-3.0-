
import pygame,random
from .settings import *

class Enemy:
    def __init__(self,x,y):
        self.rect=pygame.Rect(x,y,40,40)
        self.speed=ENEMY_SPEED
        self.health=20

    def update(self,player_x):
        if player_x > self.rect.x:
            self.rect.x += 1
        else:
            self.rect.x -= 1
        self.rect.y += 0.05

    def draw(self,screen):
        pygame.draw.rect(screen,RED,self.rect)

class Boss:
    def __init__(self):
        self.rect=pygame.Rect(WIDTH//2-100,50,200,80)
        self.health=300

    def draw(self,screen):
        pygame.draw.rect(screen,(200,0,200),self.rect)

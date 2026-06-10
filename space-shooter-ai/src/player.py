
import pygame
from .settings import *

class Player:
    def __init__(self):
        self.rect=pygame.Rect(WIDTH//2-25,HEIGHT-80,50,50)
        self.speed=PLAYER_SPEED
        self.health=100
        self.lives=3

    def update(self,keys):
        if keys[pygame.K_LEFT]:
            self.rect.x-=self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x+=self.speed
        self.rect.x=max(0,min(WIDTH-self.rect.width,self.rect.x))

    def draw(self,screen):
        pygame.draw.rect(screen,BLUE,self.rect)

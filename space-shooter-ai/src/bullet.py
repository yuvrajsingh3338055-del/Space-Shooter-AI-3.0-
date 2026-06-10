
import pygame

class Bullet:
    def __init__(self,x,y,dy,color):
        self.rect=pygame.Rect(x,y,6,12)
        self.dy=dy
        self.color=color

    def update(self):
        self.rect.y+=self.dy

    def draw(self,screen):
        pygame.draw.rect(screen,self.color,self.rect)

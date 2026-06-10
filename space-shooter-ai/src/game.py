
import pygame,random
from .settings import *
from .player import Player
from .enemy import Enemy,Boss
from .bullet import Bullet

class Game:
    def __init__(self):
        pygame.init()
        self.screen=pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption("Space Shooter AI 3.0")
        self.clock=pygame.time.Clock()
        self.font=pygame.font.SysFont(None,36)

        self.player=Player()
        self.player_bullets=[]
        self.enemy_bullets=[]
        self.enemies=[Enemy(random.randint(50,850),random.randint(20,200)) for _ in range(8)]
        self.boss=None
        self.score=0
        self.wave=1

    def spawn_wave(self):
        self.wave+=1
        self.enemies=[Enemy(random.randint(50,850),random.randint(20,200)) for _ in range(8+self.wave)]

    def run(self):
        running=True
        shoot_cd=0

        while running:
            self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    running=False

            keys=pygame.key.get_pressed()
            self.player.update(keys)

            if shoot_cd>0:
                shoot_cd-=1

            if keys[pygame.K_SPACE] and shoot_cd==0:
                self.player_bullets.append(Bullet(self.player.rect.centerx,self.player.rect.top,-BULLET_SPEED,WHITE))
                shoot_cd=12

            for b in self.player_bullets[:]:
                b.update()
                if b.rect.bottom<0:
                    self.player_bullets.remove(b)

            for e in self.enemies[:]:
                e.update(self.player.rect.x)

                if random.randint(1,150)==1:
                    self.enemy_bullets.append(Bullet(e.rect.centerx,e.rect.bottom,5,RED))

                for b in self.player_bullets[:]:
                    if e.rect.colliderect(b.rect):
                        e.health-=10
                        self.player_bullets.remove(b)
                        if e.health<=0:
                            self.enemies.remove(e)
                            self.score+=10
                            break

            for b in self.enemy_bullets[:]:
                b.update()
                if b.rect.colliderect(self.player.rect):
                    self.player.health-=10
                    self.enemy_bullets.remove(b)

            if not self.enemies and self.boss is None:
                if self.wave>=3:
                    self.boss=Boss()
                else:
                    self.spawn_wave()

            if self.boss:
                for b in self.player_bullets[:]:
                    if self.boss.rect.colliderect(b.rect):
                        self.boss.health-=10
                        self.player_bullets.remove(b)
                if self.boss.health<=0:
                    self.score+=500
                    self.boss=None

            self.screen.fill(BLACK)

            for e in self.enemies:
                e.draw(self.screen)

            if self.boss:
                self.boss.draw(self.screen)

            self.player.draw(self.screen)

            for b in self.player_bullets:
                b.draw(self.screen)

            for b in self.enemy_bullets:
                b.draw(self.screen)

            txt=self.font.render(f"Score: {self.score}  Health: {self.player.health}  Wave: {self.wave}",True,WHITE)
            self.screen.blit(txt,(10,10))

            if self.player.health<=0:
                over=self.font.render("GAME OVER",True,RED)
                self.screen.blit(over,(WIDTH//2-100,HEIGHT//2))

            pygame.display.flip()

        pygame.quit()

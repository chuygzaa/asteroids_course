from circleshape import CircleShape
import pygame
from constants import SHOT_RADIUS, LINE_WIDTH


class Shot (CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y,SHOT_RADIUS)

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,SHOT_RADIUS,LINE_WIDTH)

    def update(self,dt):
        self.position+=dt*self.velocity
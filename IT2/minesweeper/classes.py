import pygame


class Entity:
  def __init__(self, pos : tuple):
    self.x = pos[0]
    self.y = pos[1]

    #print(self.x)
    #print(self.y)

class Box(Entity):
  def __init__(self, pos : tuple, size : int, color : str):
    super().__init__(pos)
    self.size = size
    self.color = color

  def draw_self(self, screen):
    pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))
  
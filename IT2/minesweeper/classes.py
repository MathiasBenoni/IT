import pygame


class Entity:
  def __init__(self, pos : tuple):
    self.x = pos[0]
    self.y = pos[1]

    #print(self.x)
    #print(self.y)

class Box(Entity):
  def __init__(self, pos : tuple, size : int, color : str, mine : bool):
    super().__init__(pos)
    self.size = size
    self.mine = mine
    self.color = color

  def draw_self(self, screen):
    pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))

  def click(self, mouse_pos : pygame.Vector2):
    rect = pygame.Rect(self.x, self.y, self.size, self.size)
    if rect.collidepoint(mouse_pos):
      return True
    return False
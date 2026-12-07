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
    self.count = 0
    self.revealed = False

  def draw_self(self, screen, font):

    if not self.revealed:
        pygame.draw.rect(screen, "blue", (self.x, self.y, self.size, self.size))
        return

    pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))


    if self.count > 0 and not self.mine:
      text = font.render(str(self.count), True, "black")
      center_x = self.x + self.size // 2
      center_y = self.y + self.size // 2
      text_rect = text.get_rect(center=(center_x, center_y))
      screen.blit(text, text_rect)

  def click(self, mouse_pos : pygame.Vector2):
    rect = pygame.Rect(self.x, self.y, self.size, self.size)
    if rect.collidepoint(mouse_pos):
      return True
    return False
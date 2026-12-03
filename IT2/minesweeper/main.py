import pygame
import classes

import random

WIDTH = 555
HEIGHT = 800
SIZE = 50
PADDING = 5

MINES = 10

defalut_color = "gray"
mine_color = "red"

def create_solution(width, height, size, padding, top_space, num_mines):
  boxes = []
  columns = (width - padding) // (size + padding)
  rows = (height - top_space - padding) // (size + padding)
  start_y = height - rows * (size + padding)


  for row in range(rows):
    for col in range(columns):
      x = padding + col * (size + padding)
      y = start_y + row * (size + padding)
      box = classes.Box((x, y), size, defalut_color)
      boxes.append(box)

  mines_in_game = []
  while len(mines_in_game) < num_mines:
    mine = random.choice(boxes)
    if mine not in mines_in_game:
      mine.color = mine_color
      mines_in_game.append(mine)

  return boxes


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
boxes = create_solution(WIDTH, HEIGHT, SIZE, PADDING, 100, MINES)

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  screen.fill((30, 30, 30))
  for box in boxes:
    box.draw_self(screen)
  pygame.display.flip()

pygame.quit()

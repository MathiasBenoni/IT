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

mines_in_game = []

def create_solution(width, height, size, padding, top_space, num_mines):
  columns = (width - padding) // (size + padding)
  rows = (height - top_space - padding) // (size + padding)
  start_y = height - rows * (size + padding)

  # grid[row][col] gives the box at that position
  grid = []
  for row in range(rows):
    row_list = []
    for col in range(columns):
      x = padding + col * (size + padding)
      y = start_y + row * (size + padding)
      box = classes.Box((x, y), size, defalut_color, False)
      row_list.append(box)
    grid.append(row_list)

  while len(mines_in_game) < num_mines:
    row = random.randint(0, rows - 1)
    col = random.randint(0, columns - 1)
    mine = grid[row][col]
    if mine not in mines_in_game:
      mine.color = mine_color
      mines_in_game.append(mine)

  return grid


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
grid = create_solution(WIDTH, HEIGHT, SIZE, PADDING, 100, MINES)

running = True
while running:


  for event in pygame.event.get():
  
      if event.type == pygame.QUIT:
        running = False
  
      if event.type == pygame.MOUSEBUTTONDOWN:
  
        mouse_pos = event.pos
  
        for row in range(len(grid)):
  
          for col in range(len(grid[row])):
            box = grid[row][col]
            if box.click(mouse_pos) and box.mine:
              print("DEAD")
              
            print("Clicked col", col, "row", row)

  screen.fill((30, 30, 30))

  for row_list in grid:
    for box in row_list:
      box.draw_self(screen)



  
  pygame.display.flip()

pygame.quit()

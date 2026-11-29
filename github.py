import pygame 
import sys 

pygame.init()
width,height=640,640
rows,column=8,8
square_size=width//column
light_square=(240,217,181)
dark_square=(181,136,199)
highlight_colour=(130,151,105)
hex_colour=(20,20,20)
screen=pygame.display.set_mode([width,height])
pygame.display.set_caption('Pygame Chess Board')

#make own branch --- put code inside --- merge inside master branch
import pygame
from Position import *

class Block():
    def __init__(self,id):
        self.id=id
        self.cells={}
        self.row_offset=0
        self.col_offset=0
        self.rotate_state=0
        self.cell_size=30
        self.colors=self.get_grid_colors()


    def move(self,rows,cols):
        self.row_offset+=rows
        self.col_offset+=cols


    def get_all_positions(self):
        rects=self.cells[self.rotate_state]
        move_positions=[]
        for pos in rects:
            position=Position(pos.row + self.row_offset,pos.col +self.col_offset)
            move_positions.append(position)
        return move_positions    





    def get_grid_colors(self):
        dark_grey=(26,31,40)
        green=(47,230,23)
        red =(232,18,18)
        orange=(226,116,17)
        yellow=(237,234,4)
        purple=(166,0,247)
        cyan=(21,204,209)
        blue=(13,64,216)

        return [dark_grey,green,red,orange,yellow,purple,cyan,blue]
    
    def draw(self,screen,offset_x,offset_y):
        rects=self.get_all_positions()

        for rect in rects:
            rectangle=pygame.Rect((self.cell_size* rect.col) + offset_x , (self.cell_size * rect.row) +offset_y,self.cell_size-1,self.cell_size-1)

            pygame.draw.rect(screen,self.colors[self.id],rectangle)      

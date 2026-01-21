from Grid import *
from Position import *
from Blocks import *
import random

class Game():

    def __init__(self):
        self.grid=grid()
        self.blocks= [IBlock(),TBlock(),OBlock(),SBlock(),ZBlock(),JBlock(),LBlock()]
        self.current_block=self.get_block()
        self.next_block=self.get_block()
        self.game_over=False
        self.score=0


    def update_score(self,cleared_rows , move_down_points):        
        self.score+=cleared_rows*100

    def get_block(self):
        if len(self.blocks)==0:
            self.blocks=[IBlock(),TBlock(),OBlock(),SBlock(),ZBlock(),JBlock(),LBlock()]
        
        block =random.choice(self.blocks)
        self.blocks.remove(block)
        return block
    
    
    
    def inside_block(self):
        tiles = self.current_block.get_all_positions()
        for pos in tiles:
            if self.grid.is_inside(pos.row,pos.col)== False:
                return False
        return True
    
    def move_left(self):
        self.current_block.move(0,-1)

        if self.inside_block() == False or self.check_collision() ==False:
            self.current_block.move(0,1)


    def move_right(self):
        self.current_block.move(0,1)

        if self.inside_block() == False or self.check_collision() ==False:
            self.current_block.move(0,-1)

    def move_down(self):
        self.current_block.move(1,0)

        if self.inside_block() == False or self.check_collision() ==False:
            self.current_block.move(-1,0)
            self.lock_block()
            

    def lock_block(self):
        tiles = self.current_block.get_all_positions()
        for pos in tiles:
            self.grid.grid[pos.row][pos.col]=self.current_block.id
        self.current_block=self.next_block
        self.next_block=self.get_block()
        com=self.grid.clear_full_rows()
        self.update_score(com,0)
        if self.check_collision()==False:
            self.game_over=True

    def check_collision(self):
        tiles = self.current_block.get_all_positions()
        for pos in tiles:
            if self.grid.fit(pos.row,pos.col) == False:
                return False
        return True

    def rotate_block(self):
        self.current_block.rotate_state+=1
        self.current_block.rotate_state%=4

        if self.inside_block()==False:
            self.current_block.rotate_state-=1
            self.current_block.rotate_state%=4

    def reset(self):
        self.grid.reset()
        self.blocks=[IBlock(),TBlock(),OBlock(),SBlock(),ZBlock(),JBlock(),LBlock()]
        self.current_block=self.get_block()
        self.next_block=self.get_block()
        self.score=0

    def draw(self,screen):
        self.grid.draw(screen)
        self.current_block.draw(screen,10,10)
        self.next_block.draw(screen,270,270)


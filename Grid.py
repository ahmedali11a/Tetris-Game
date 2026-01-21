import pygame

class grid:
    def __init__(self):
        self.num_rows=20
        self.num_cols=10
        self.cell_size=30
        self.grid=[[0 for i in range(self.num_cols)] for j in range(self.num_rows)]
        self.colors=self.get_grid_colors()


    def display_grid(self):
        for row in range(self.num_rows):
            for col in range(self.num_cols):
                print(self.grid[row][col] ,end=" ")
            print()


    def is_inside(self,row,col):
        if row >=0 and row < self.num_rows and col >= 0 and col <self.num_cols:
            return True
        return False


    def fit(self,row,col):
        if self.grid[row][col]==0:
            return True
        return False

    def check_completed_row(self,row):
        
        for col in range(self.num_cols):
            if self.grid[row][col]==0:
                return False
        return True
    
    def clear_row(self,row):
        for col in range(self.num_cols):
            self.grid[row][col]=0

    def move_row_down(self,row,num_of_rows):
        for col in range(self.num_cols):
            self.grid[row+num_of_rows][col]=self.grid[row][col]
            self.grid[row][col]=0

    def clear_full_rows(self):
        completed=0
        for row in range(self.num_rows-1,0,-1):
            if self.check_completed_row(row):
                self.clear_row(row)
                completed+=1
            else:
                if completed >0:
                    self.move_row_down(row,completed)

        return completed
    

    def reset(self):
        for row in range(self.num_rows):
            for col in range(self.num_cols):
                self.grid[row][col]=0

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
    

    def draw(self,screen):
        for row in range(self.num_rows):
            for col in range(self.num_cols):
                cell_value=self.grid[row][col]
                self.cell_rect=pygame.Rect(self.cell_size*col+10,self.cell_size*row+10,self.cell_size-1,self.cell_size-1)
                pygame.draw.rect(screen,self.colors[cell_value],self.cell_rect)


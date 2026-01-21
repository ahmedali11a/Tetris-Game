import pygame , sys
from game import *


pygame.init()

screen = pygame.display.set_mode((500,620))

score_font =pygame.font.Font(None,40)
next_font=pygame.font.Font(None,40)
game_over_font=pygame.font.Font(None,40)

score_surface=score_font.render("Score",True,(255,255,255))
next_surface=next_font.render("Next",True,(255,255,255))
game_over_surface=game_over_font.render("Game Over",True,(255,255,255))

score_rect=pygame.Rect(320,55,170,60)
next_rect=pygame.Rect(320,215,170,180)

dark_blue= (44,44,127)

clock =pygame.Clock()


game = Game()

GAME_UPDATE = pygame.USEREVENT


BASE_SPEED = 700       
MIN_SPEED = 100        
LEVEL_UP_SCORE = 100   

current_speed = BASE_SPEED
pygame.time.set_timer(GAME_UPDATE, current_speed)




while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if game.game_over==True:
                game.game_over=False
                game.reset()
            if event.key == pygame.K_LEFT and game.game_over==False:
                game.move_left()
            if event.key ==pygame.K_RIGHT and game.game_over==False:
                game.move_right()
            if event.key == pygame.K_DOWN and game.game_over==False:
                game.move_down()
            if event.key == pygame.K_UP and game.game_over==False:
                game.rotate_block()
        if event.type == GAME_UPDATE and game.game_over==False:
            game.move_down()

    level = game.score // LEVEL_UP_SCORE
    new_speed = max(BASE_SPEED - level * 50, MIN_SPEED)

    if new_speed != current_speed:
        current_speed = new_speed
        pygame.time.set_timer(GAME_UPDATE, current_speed)


    score_value_surface=score_font.render(str(game.score),True,(255,255,255))
    screen.fill(dark_blue)
    game.draw(screen)
    screen.blit(score_surface,(365,20,50,50))
    if game.game_over==True:
        screen.blit(game_over_surface,(320,450,50,50))
    
    screen.blit(next_surface,(375,180,50,50))
    pygame.draw.rect(screen,(50,50,50),score_rect,0,10)
    screen.blit(score_value_surface,score_value_surface.get_rect(centerx=score_rect.centerx,centery=score_rect.centery))
    pygame.display.update()
    pygame.draw.rect(screen,(50,50,50),next_rect,0,10)

   
    clock.tick(60) 

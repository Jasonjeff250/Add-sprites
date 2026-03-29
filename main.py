import pygame
pygame.init()
screen=pygame.display.set_mode((800,400))
clock=pygame.time.Clock()
bg=pygame.image.load("Background.png")
player=pygame.image.load("Player.png")
obstacle=pygame.image.load("Obstacle.png")
#set the starting position of the players
px,py=100,300
ex,ey=0,300#enemy position
jump=False
speed=10
game_over=False
running=True
while running:
    #draw bg imgae
    screen.blit(bg,(0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    #check for keyboard input
    keys= pygame.key.get_pressed()
    if not game_over:
        if not jump and keys[pygame.K_UP]:
            jump = True
        if jump:
            #move up
            py-=speed
            #reduce the speed
            speed-=1
        #return back to the ground
        if speed <-10:
            jump=False
            speed=10
            py=300
        #move the obstacle left to right
        ex+=10
        #if the obstacle goes off the screen-restart it at the beginning
        if ex>800:
            ex=-50
        #collision frames
        player_rect=player.get_rect(topleft=(px,py))
        obstacle_rect=obstacle.get_rect(topleft=(ex,ey))
        if player_rect.colliderect(obstacle_rect):
            game_over=True
  # draw player and enemy
    screen.blit(player, (px,py))
    screen.blit(obstacle, (ex,ey))
    # update screen
    pygame.display.update()
    clock.tick(60)
pygame.QUIT



import pygame, sys
mainclock = pygame.time.Clock()
pygame.init()
pygame.display.set_caption('Test')
screen = pygame.display.set_mode((500,500),pygame.RESIZABLE)
while True:

    screen.fill((255,255,255))
    pygame.draw.circle(screen,(255,0,0),(250,250),50)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            if event.type == pygame.VIDEORESIZE:
                screen = pygame.display.set_mode((event.w, event.h),pygame.RESIZABLE)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
    pygame.display.update()
    mainclock.tick(60)

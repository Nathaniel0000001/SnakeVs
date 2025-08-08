import pygame.font
from MainGame import*

pygame.init()
res = (800, 800)
red = (255, 0, 0)
white = (255, 255, 255)
light_blue = (0, 255, 255)
blue = (0, 55, 55)
color = red
font = pygame.font.SysFont('bahnschrift', 21, bold=10)

font2 = pygame.font.Font('INVASION2000.TTF', 120)
screen = pygame.display.set_mode(res)


def button_text():
    msg = font.render("START", True, (0, 0, 0))
    x = 400
    y = 620
    text_rect = msg.get_rect(center=(x, y))
    screen.blit(msg, text_rect)

    msg = font2.render("Snake Vs.", True, light_blue)
    x = 400
    y = 200
    text_rect = msg.get_rect(center=(x, y))
    screen.blit(msg, text_rect)


def button():
    block_Rect = pygame.Rect(300, 600, 200, 50)
    pygame.draw.rect(screen, color, block_Rect)

    button_text()
    pygame.display.update()


run = True
while run:
    for event in pygame.event.get():
        button()
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == MOUSEBUTTONDOWN:
            if 300 <= mouse[0] <= 300 + 200 and 600 <= mouse[1] <= 600 + 50:
                main_menu()
                pygame.time.delay(200)
                run = False

    screen.fill((0, 0, 0))
    mouse = pygame.mouse.get_pos()
    if 300 <= mouse[0] <= 300 + 200 and 600 <= mouse[1] <= 600 + 50:
        color = white
    else:
        color = red

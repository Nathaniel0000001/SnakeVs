import pygame
import random
import sys, time
from pygame.locals import *
from pygame.math import *

def main_game():
    class SNAKE:
        def __init__(self):
            self.head = None
            self.body = [Vector2(5, 10), Vector2(4, 10), Vector2(3, 10)]
            self.direction = Vector2(0, 0)
            self.new_duplicate = False

        def draw(self):
            self.head_direction()

            for index, block in enumerate(self.body):
                x_pos = int(block.x * delta_x)
                y_pos = int(block.y * delta_x)
                block_rect = pygame.Rect(x_pos, y_pos, delta_x, delta_x)

                if index == 0:
                    screen.blit(self.head, block_rect)
                else:
                    screen.blit(player1, block_rect)

        def head_direction(self):
            head_position = self.body[1] - self.body[0]
            if head_position == Vector2(1, 0):
                self.head = p1_head_left
            elif head_position == Vector2(-1, 0):
                self.head = p1_head_right
            elif head_position == Vector2(0, 1):
                self.head = p1_head_up
            elif head_position == Vector2(0, -1):
                self.head = p1_head_down

        def move_snake(self):

            if self.new_duplicate:
                duplicate = self.body[:]
                duplicate.insert(0, duplicate[0] + self.direction)
                self.body = duplicate[:]
                self.new_duplicate = False
            else:
                duplicate = self.body[:-1]
                duplicate.insert(0, duplicate[0] + self.direction)
                self.body = duplicate[:]

        def add_block(self):
            self.new_duplicate = True

        def reset(self):
            self.body = [Vector2(5, 10), Vector2(4, 10), Vector2(3, 10)]
            self.direction = Vector2(0, 0)

    class SNAKE2:
        def __init__(self):
            self.head = None
            self.body = [Vector2(5, 5), Vector2(4, 5), Vector2(3, 5)]
            self.direction = Vector2(0, 0)
            self.new_duplicate = False

        def draw(self):
            self.head_direction()
            for index, block in enumerate(self.body):
                x_pos = int(block.x * delta_x)
                y_pos = int(block.y * delta_x)
                block_rect = pygame.Rect(x_pos, y_pos, delta_x, delta_x)

                if index == 0:
                    screen.blit(self.head, block_rect)
                else:
                    screen.blit(player2, block_rect)

        def head_direction(self):
            head_position = self.body[1] - self.body[0]
            if head_position == Vector2(1, 0):
                self.head = p2_head_left
            elif head_position == Vector2(-1, 0):
                self.head = p2_head_right
            elif head_position == Vector2(0, 1):
                self.head = p2_head_up
            elif head_position == Vector2(0, -1):
                self.head = p2_head_down

        def move_snake(self):

            if self.new_duplicate:
                duplicate = self.body[:]
                duplicate.insert(0, duplicate[0] + self.direction)
                self.body = duplicate[:]
                self.new_duplicate = False
            else:
                duplicate = self.body[:-1]
                duplicate.insert(0, duplicate[0] + self.direction)
                self.body = duplicate[:]

        def add_block(self):
            self.new_duplicate = True

        def reset(self):
            self.body = [Vector2(5, 5), Vector2(4, 5), Vector2(3, 5)]
            self.direction = Vector2(0, 0)

    class FRUIT:
        def __init__(self):
            self.pos = None
            self.y = None
            self.x = None
            self.randomize()

        def draw_fruit(self):
            fruit_rect = pygame.Rect(int(self.pos.x * delta_x), int(self.pos.y * delta_x), delta_x, delta_x)
            screen.blit(fruit, fruit_rect)

        def randomize(self):
            self.x = random.randint(0, delta_y - 1)
            self.y = random.randint(0, delta_y - 1)
            self.pos = Vector2(self.x, self.y)

    class FRUIT2:
        def __init__(self):
            self.pos = None
            self.y = None
            self.x = None
            self.randomize()

        def draw_fruit(self):
            fruit2_rect = pygame.Rect(int(self.pos.x * delta_x), int(self.pos.y * delta_x), delta_x, delta_x)
            screen.blit(fruit, fruit2_rect)

        def randomize(self):
            self.x = random.randint(0, delta_y - 1)
            self.y = random.randint(0, delta_y - 1)
            self.pos = Vector2(self.x, self.y)

    class MAIN:
        def __init__(self):
            self.snake = SNAKE()
            self.fruit = FRUIT()
            self.snake2 = SNAKE2()
            self.fruit2 = FRUIT2()
            self.snake_lives = 3
            self.snake2_lives = 3
            self.score_p1 = 0
            self.score_p2 = 0
            self.red = (255, 0, 0)
            self.blue = (0, 0, 255)
            self.white = (255, 255, 255)
            self.color2 = self.red
            self.color3 = self.red
            self.font2 = pygame.font.SysFont('bahnschrift', 70, bold=10)



        def update(self):
            self.snake2.move_snake()
            self.snake.move_snake()
            self.collision_fruit()
            self.collision_check_p1()
            self.collision_check_p2()
            self.check_fail()
            self.self_collision_p1()
            self.self_collision_p2()
            self.Enter()
            self.game_over()
            pygame.display.update()

        def draw_elements(self):
            self.snake.draw()
            self.snake2.draw()
            self.fruit.draw_fruit()
            self.fruit2.draw_fruit()
            self.draw_score_P1()
            self.draw_score_P2()
            self.Enter()
            self.game_over()
            pygame.display.update()

        def collision_fruit(self):
            # if both fruit's position is equal
            if self.fruit.pos == self.fruit2.pos:
                self.fruit.randomize()
                self.fruit2.randomize()

        def collision_check_p1(self):
            # if player 1 snake head collide with fruit
            if self.fruit.pos == self.snake.body[0]:
                self.fruit.randomize()
                self.snake.add_block()
                self.score_p1 += random.randint(1, 2)
            # if player 1 snake body is equal to fruit position
            if self.fruit.pos == self.snake.body[1:]:
                self.fruit.randomize()
            # if player 1 snake body is equal to fruit position
            if self.fruit.pos == self.snake.body[2:]:
                self.fruit.randomize()

            # same code but for fruit2
            if self.fruit2.pos == self.snake.body[0]:
                self.fruit2.randomize()
                self.snake.add_block()
                self.score_p1 += random.randint(1, 2)
            if self.fruit2.pos == self.snake.body[1:]:
                self.fruit2.randomize()
            if self.fruit2.pos == self.snake.body[2:]:
                self.fruit2.randomize()

        def collision_check_p2(self):
            # if player 2 snake head collide with fruit
            if self.fruit.pos == self.snake2.body[0]:
                self.fruit.randomize()
                self.snake2.add_block()
                self.score_p2 += random.randint(1, 2)
            # if player 2 snake body is equal to fruit position
            if self.fruit.pos == self.snake2.body[1:]:
                self.fruit.randomize()
            # if player 2 snake body is equal to fruit position
            if self.fruit.pos == self.snake2.body[2:]:
                self.fruit.randomize()

            # same code but for fruit 2
            if self.fruit2.pos == self.snake2.body[0]:
                self.fruit2.randomize()
                self.snake2.add_block()
                self.score_p2 += random.randint(1, 2)
            if self.fruit2.pos == self.snake2.body[1:]:
                self.fruit.randomize()
            if self.fruit2.pos == self.snake2.body[2:]:
                self.fruit.randomize()

        def check_fail(self):
            fail = True

            if not 0 <= self.snake.body[0].x < delta_y and not 0 <= self.snake2.body[0].x < delta_y:
                self.snake_lives -= 1
                self.snake2_lives -= 1
                self.reset_players()
                fail = False

            if not 0 <= self.snake.body[0].y < delta_y and not 0 <= self.snake2.body[0].y < delta_y:
                self.snake_lives -= 1
                self.snake2_lives -= 1
                self.reset_players()
                fail = False

            if game.snake.direction == Vector2(0, 0) or game.snake2.direction == Vector2(0, 0):
                fail = False

            if self.snake.direction == Vector2(0, 0) or self.snake2.direction == Vector2(0, 0):
                self.snake2.reset()
                self.snake.reset()

            if fail == True:
                # if player 1 collides with the wall
                if not 0 <= self.snake.body[0].x < delta_y or not 0 <= self.snake.body[0].y < delta_y:
                    self.decrease_lives()
                    self.snake.reset()

                # if player 1 collides with the wall
                if not 0 <= self.snake2.body[0].x < delta_y or not 0 <= self.snake2.body[0].y < delta_y:
                    self.decrease_lives2()
                    self.snake2.reset()

                # if player 2 snake head collides with player 1 snake
                for block2 in self.snake.body[1:]:
                    if block2 == self.snake2.body[0]:
                        self.collision_score()

                # if player 1 snake head collides with player 2 snake
                for block in self.snake2.body[1:]:
                    if block == self.snake.body[0]:
                        self.collision_score()

        def self_collision_p1(self):
            # code if player 1 snake collides with its body
            collideP1 = True

            if self.snake.direction == Vector2(0, 0):
                collideP1 = False

            if collideP1 == True:
                for block in self.snake.body[1:]:
                    if block == self.snake.body[0]:
                        self.decrease_lives()
                        self.reset_players()
                        return

        def self_collision_p2(self):
            # if player 2 snake collides with its body
            collideP2 = True
            if self.snake2.direction == Vector2(0, 0):
                collideP2 = False
            if collideP2 == True:
                for block2 in self.snake2.body[1:]:
                    if block2 == self.snake2.body[0]:
                        self.decrease_lives2()
                        self.reset_players()
                        return

        def draw_score_P1(self):
            # shows player 1's strength on screen
            self.score_text = str(len(self.snake.body) - 3)
            score_surface = game_font.render(f"P1 Strength: {self.score_text}", True, (255, 255, 255))
            score_x = int(delta_x * delta_y - 160)
            score_y = int(delta_x * delta_y - 40)
            text_rect = (score_x, score_y)
            screen.blit(score_surface, text_rect)

            # shows player 1's Health on screen
            score_surface = game_font.render(f"P1 Health: {self.snake_lives}", True, (255, 255, 255))
            score_x = int(delta_x * delta_y - 160)
            score_y = int(delta_x * delta_y - 60)
            text_rect = (score_x, score_y)
            screen.blit(score_surface, text_rect)

            score_surface = game_font.render(f"P1 Score: {self.score_p1}", True, (255, 255, 255))
            score_x = int(delta_x * delta_y - 140)
            score_y = int(delta_x * delta_y - 780)
            text_rect = (score_x, score_y)
            screen.blit(score_surface, text_rect)

        def draw_score_P2(self):
            # shows player 2's strength on screen
            self.score_text2 = str(len(self.snake2.body) - 3)
            score_surface2 = game_font.render(f"P2 Strength: {self.score_text2}", True, (255, 255, 255))
            score_x = int(delta_x * delta_y - 790)
            score_y = int(delta_x * delta_y - 40)
            text_rect = (score_x, score_y)
            screen.blit(score_surface2, text_rect)

            # shows player 2's strength on screen
            score_surface2 = game_font.render(f"P2 Health: {self.snake2_lives}", True, (255, 255, 255))
            score_x = int(delta_x * delta_y - 790)
            score_y = int(delta_x * delta_y - 60)
            text_rect = (score_x, score_y)
            screen.blit(score_surface2, text_rect)

            score_surface = game_font.render(f"P2 Score: {self.score_p2}", True, (255, 255, 255))
            score_x = int(delta_x * delta_y - 790)
            score_y = int(delta_x * delta_y - 780)
            text_rect = (score_x, score_y)
            screen.blit(score_surface, text_rect)

        def decrease_lives(self):
            lives1 = True
            if self.snake_lives == 0 or self.snake2_lives == 0:
                lives1 = False

            if lives1 == True:
                self.snake_lives -= 1

        def decrease_lives2(self):
            lives2 = True
            if self.snake_lives == 0 or self.snake2_lives == 0:
                lives2 = False

            if lives2 == True:
                self.snake2_lives -= 1

        def Enter(self):
            Enter = False
            if self.snake_lives == 0 or self.snake2_lives == 0:
                Enter = False
            elif self.snake.direction == Vector2(0, 0) or self.snake2.direction == Vector2(0, 0):
                Enter = True
            if Enter:
                score_surface = game_font.render("press ENTER to move", True, (255, 255, 255))
                score_x = int(delta_x * delta_y)
                score_y = int(delta_x * delta_y)
                score_rect = score_surface.get_rect(center=((score_x / 2), (score_y / 2)))
                screen.blit(score_surface, score_rect)

        def game_over(self):
            gameOver = False
            if self.snake_lives <= 0 or self.snake2_lives <= 0:
                gameOver = True

            if gameOver == True:
                # if both player's health is = 0
                if self.snake2_lives == self.snake_lives:
                    self.tie_result()

                    # if player 1 health is = 0
                elif self.snake_lives == 0:
                    self.P2_Win()

                    # if player 2 health is = 0
                elif self.snake2_lives == 0:
                    self.P1_Win()

            pygame.display.update()

        def tie_result(self):

            # fills the screen indicating that the match is tied
            screen.fill((0, 0, 0))
            msg = self.font2.render("TIE", True, (0, 255, 0))
            tie_x = int(((delta_x * delta_y) / 2))
            tie_y = int(((delta_x * delta_y) / 2) - 50)
            text_rect = msg.get_rect(center=(tie_x, tie_y))
            screen.blit(msg, text_rect)
            self.game_over_scores()
            self.game_over_button_text()
            pygame.display.update()

        def P2_Win(self):
            # fills the screen indicating that Player 2 wins
            screen.fill((0, 0, 0))
            msg = self.font2.render("PLAYER 2 WINS", True, self.blue)
            x = int(((delta_x * delta_y) / 2))
            y = int(((delta_x * delta_y) / 2) - 50)
            text_rect = msg.get_rect(center=(x, y))
            screen.blit(msg, text_rect)
            self.game_over_scores()
            self.game_over_button_text()
            pygame.display.update()

        def game_over_button_text(self):
            msg2 = font.render("Press Left Alt to go to menu", True, self.white)
            x2 = 100
            y2 = 750
            text_rect = msg2.get_rect(center=(x2, y2))
            screen.blit(msg2, text_rect)

            msg3 = font.render("Press Enter to Restart", True, self.white)
            x3 = 700
            y3 = 750
            text_rect = msg3.get_rect(center=(x3, y3))
            screen.blit(msg3, text_rect)

        def P1_Win(self):
            # fills the screen indicating that Player 1 wins
            screen.fill((0, 0, 0))
            msg = self.font2.render("PLAYER 1 WINS", True, self.red)
            x = int(((delta_x * delta_y) / 2))
            y = int(((delta_x * delta_y) / 2) - 50)
            text_rect = msg.get_rect(center=(x, y))
            screen.blit(msg, text_rect)
            self.game_over_scores()
            self.game_over_button_text()
            pygame.display.update()

        def collision_score(self):
            score = True
            if score:
                # if both player's strength is equal when they collide
                if self.score_text2 == self.score_text:
                    self.snake_lives -= 1
                    self.snake2_lives -= 1
                # if player 2 has more strength when it collides to player 1
                elif self.score_text2 > self.score_text:
                    self.decrease_lives()
                    self.score_p2 += 2
                # if player 1 has more strength when it collides to player 1
                elif self.score_text2 < self.score_text:
                    self.decrease_lives2()
                    self.score_p1 += 2

                self.reset_players()

        def game_over_scores(self):
            msg = game_font.render(f"PLAYER 1 Score: {self.score_p1}", True, (255, 255, 255))
            x = int((((delta_x * delta_y) / 2) - 90))
            y = int((((delta_x * delta_y) / 2) + 40))
            text_rect = (x, y)
            screen.blit(msg, text_rect)

            msg = game_font.render(f"PLAYER 2 Score: {self.score_p2}", True, (255, 255, 255))
            x = int((((delta_x * delta_y) / 2) - 90))
            y = int((((delta_x * delta_y) / 2) + 60))
            text_rect = (x, y)
            screen.blit(msg, text_rect)

        def reset_players(self):
            self.snake.reset()
            self.snake2.reset()

        def reset_foods(self):
            self.fruit.randomize()
            self.fruit2.randomize()

        def reset_scores(self):
            self.score_p1 = 0
            self.score_p2 = 0

        def reset_lives(self):
            self.snake2_lives = 3
            self.snake_lives = 3

    pygame.init()
    pygame.display.set_caption('Snake Vs.')
    delta_x = 40
    delta_y = 20
    screen = pygame.display.set_mode((delta_y * delta_x, delta_y * delta_x))
    clock = pygame.time.Clock()
    SCREEN_UPDATE = pygame.USEREVENT
    pygame.time.set_timer(SCREEN_UPDATE, 80)

    p1_head_up = pygame.image.load("Assets/P1_Head_up.png").convert_alpha()
    p1_head_up = pygame.transform.scale(p1_head_up, (40, 40))
    p1_head_down = pygame.image.load("Assets/P1_Head_down.png").convert_alpha()
    p1_head_down = pygame.transform.scale(p1_head_down, (40, 40))
    p1_head_right = pygame.image.load("Assets/P1_Head_right.png").convert_alpha()
    p1_head_right = pygame.transform.scale(p1_head_right, (40, 40))
    p1_head_left = pygame.image.load("Assets/P1_Head_left.png").convert_alpha()
    p1_head_left = pygame.transform.scale(p1_head_left, (40, 40))

    p2_head_up = pygame.image.load("Assets/P2_Head_up.png").convert_alpha()
    p2_head_up = pygame.transform.scale(p2_head_up, (40, 40))
    p2_head_down = pygame.image.load("Assets/P2_Head_down.png").convert_alpha()
    p2_head_down = pygame.transform.scale(p2_head_down, (40, 40))
    p2_head_right = pygame.image.load("Assets/P2_Head_right.png").convert_alpha()
    p2_head_right = pygame.transform.scale(p2_head_right, (40, 40))
    p2_head_left = pygame.image.load("Assets/P2_Head_left.png").convert_alpha()
    p2_head_left = pygame.transform.scale(p2_head_left, (40, 40))

    player1 = pygame.image.load("Assets/P1_Body.png").convert_alpha()
    player1 = pygame.transform.scale(player1, (40, 40))

    player2 = pygame.image.load("Assets/P2_Body.png").convert_alpha()
    player2 = pygame.transform.scale(player2, (40, 40))

    fruit = pygame.image.load("Assets/apple.png").convert_alpha()
    fruit = pygame.transform.scale(fruit, (40, 40))

    bg = pygame.image.load("Assets/checkered.jpg").convert_alpha()
    bg = pygame.transform.scale(bg, (800, 800))

    game_font = pygame.font.SysFont('bahnschrift', 20, bold=2)
    pygame.font.SysFont('bahnschrift', 40, bold=4)
    font = pygame.font.SysFont('bahnschrift', 10, bold=4)

    game = MAIN()

    running = True
    pause = False
    game_over = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == SCREEN_UPDATE:
                game.update()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if game.snake_lives <= 0 or game.snake2_lives <= 0:
                    game_over = True
                    pause = False
                    game.game_over()
                    time.sleep(0.3)
                    pygame.display.update()
                    if event.key == pygame.K_RETURN:
                        game.reset_lives()
                        game.reset_scores()
                        game.reset_foods()
                        game_over = False

                    if event.key == pygame.K_LALT:
                        main_menu()
                        running = False

                elif game.snake.direction == Vector2(0, 0) or game.snake2.direction == Vector2(0, 0):
                    pause = True
                if pause:
                    if event.key == pygame.K_RETURN:
                        pause = False
                        game.snake.direction = Vector2(1, 0)
                        game.snake2.direction = Vector2(1, 0)
                if not pause or game_over:
                    # controls for player 1
                    if event.key == pygame.K_UP:
                        if game.snake.direction.y != 1:
                            game.snake.direction = Vector2(0, -1)

                    if event.key == pygame.K_RIGHT:
                        if game.snake.direction.x != -1:
                            game.snake.direction = Vector2(1, 0)

                    if event.key == pygame.K_DOWN:
                        if game.snake.direction.y != -1:
                            game.snake.direction = Vector2(0, 1)

                    if event.key == pygame.K_LEFT:
                        if game.snake.direction.x != 1:
                            game.snake.direction = Vector2(-1, 0)

                    # controls for player2
                    if event.key == pygame.K_w:
                        if game.snake2.direction.y != 1:
                            game.snake2.direction = Vector2(0, -1)

                    if event.key == pygame.K_d:
                        if game.snake2.direction.x != -1:
                            game.snake2.direction = Vector2(1, 0)

                    if event.key == pygame.K_s:
                        if game.snake2.direction.y != -1:
                            game.snake2.direction = Vector2(0, 1)

                    if event.key == pygame.K_a:
                        if game.snake2.direction.x != 1:
                            game.snake2.direction = Vector2(-1, 0)
        try:
            if not pause or game_over:
                running = True

        except Exception as e:
            game_over = True
            pause = True
            game.game_over()

        screen.blit(bg, (0, 0))
        game.draw_elements()
        pygame.display.update()
        clock.tick(60)


class main_menu:
    pygame.display.set_caption("Snake Vs.")

    def __init__(self):
        pygame.init()
        res = (800, 800)
        self.red = (255, 0, 0)
        self.white = (255, 255, 255)
        self.color = self.red
        self.color2 = self.red
        self.color3 = self.red
        self.screen = pygame.display.set_mode(res)
        self.font = pygame.font.SysFont('bahnschrift', 20, bold=4)
        self.font2 = pygame.font.Font('INVASION2000.TTF', 100)
        self.Run()

    def button_text(self):
        msg = self.font2.render("MAIN MENU", True, self.white)
        x = 400
        y = 200
        text_rect = msg.get_rect(center=(x, y))
        self.screen.blit(msg, text_rect)

        msg = self.font.render("START GAME", True, (0, 0, 0))
        x = 400
        y = 420
        text_rect = msg.get_rect(center=(x, y))
        self.screen.blit(msg, text_rect)

        msg2 = self.font.render("MANUAL", True, (0, 0, 0))
        x2 = 400
        y2 = 520
        text_rect = msg2.get_rect(center=(x2, y2))
        self.screen.blit(msg2, text_rect)

        msg3 = self.font.render("QUIT", True, (0, 0, 0))
        x3 = 400
        y3 = 620
        text_rect = msg3.get_rect(center=(x3, y3))
        self.screen.blit(msg3, text_rect)

    def button(self):
        rect1 = pygame.Rect(300, 400, 200, 50)
        pygame.draw.rect(self.screen, self.color, rect1)

        Rect2 = pygame.Rect(300, 500, 200, 50)
        pygame.draw.rect(self.screen, self.color2, Rect2)

        Rect3 = pygame.Rect(300, 600, 200, 50)
        pygame.draw.rect(self.screen, self.color3, Rect3)
        self.button_text()
        pygame.display.update()

    def Run(self):

        global mouse
        run = True

        while run:
            for event in pygame.event.get():
                self.button()
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == MOUSEBUTTONDOWN:
                    if 300 <= mouse[0] <= 300 + 200 and 400 <= mouse[1] <= 400 + 50:
                        main_game()
                        run = False

                    elif 300 <= mouse[0] <= 300 + 200 and 500 <= mouse[1] <= 500 + 50:
                        manual_main()
                        run = False

                    elif 300 <= mouse[0] <= 300 + 200 and 600 <= mouse[1] <= 600 + 50:
                        pygame.quit()
                        sys.exit()

            self.screen.fill((0, 0, 0))
            mouse = pygame.mouse.get_pos()
            if 300 <= mouse[0] <= 300 + 200 and 400 <= mouse[1] <= 400 + 50:
                self.color = self.white
            else:
                self.color = self.red

            if 300 <= mouse[0] <= 300 + 200 and 500 <= mouse[1] <= 500 + 50:
                self.color2 = self.white
            else:
                self.color2 = self.red

            if 300 <= mouse[0] <= 300 + 200 and 600 <= mouse[1] <= 600 + 50:
                self.color3 = self.white
            else:
                self.color3 = self.red


def manual_main():
    pygame.display.set_caption("Snake Vs.")

    class PAGE1:
        def __init__(self):
            pygame.init()
            res1 = (800, 800)
            self.black = (0, 0, 0)
            self.red = (255, 0, 0)
            self.white = (255, 255, 255)
            self.green = (155, 200, 155)
            self.color = self.red
            self.color2 = self.red
            self.color3 = (0, 255, 255)
            self.screen = pygame.display.set_mode(res1)
            self.font = pygame.font.SysFont('bahnschrift', 20, bold=4)
            self.result_font = pygame.font.SysFont('bahnschrift', 40, bold=4)
            self.second_font = pygame.font.SysFont('bahnschrift', 30, bold=4)
            self.Run()

        def button_text1(self):
            msg = self.font.render("PREVIOUS", True, (0, 0, 0))
            x = 260
            y = 710
            pos = x, y
            self.screen.blit(msg, pos)

        def button1(self):
            Rect1 = pygame.Rect(240, 700, 150, 50)
            pygame.draw.rect(self.screen, self.color, Rect1)

            self.button_text1()

        def button_text2(self):
            msg2 = self.font.render("NEXT", True, (0, 0, 0))
            x2 = 485
            y2 = 710
            pos2 = x2, y2
            self.screen.blit(msg2, pos2)

        def button2(self):

            Rect2 = pygame.Rect(440, 700, 150, 50)
            pygame.draw.rect(self.screen, self.color2, Rect2)

            self.button_text2()

        def button_text3(self):
            msg2 = self.font.render("MENU", True, (0, 0, 0))
            x2 = 25
            y2 = 20
            pos2 = x2, y2
            self.screen.blit(msg2, pos2)

        def button3(self):

            Rect2 = pygame.Rect(10, 10, 100, 50)
            pygame.draw.rect(self.screen, self.color3, Rect2)

            self.button_text3()

        def PAGE1_text(self):
            # fills the screen indicating that Player 1 wins
            msg = self.result_font.render("CONTROLS", True, self.green)
            x = int((800 / 2))
            y = int((100 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.second_font.render("PLAYER 2", True, (0, 0, 255))
            x = int((400 / 2))
            y = int((250 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("w - move up", True, (255, 255, 255))
            x = int((400 / 2))
            y = int((310 / 2) + 28)
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("a - move left", True, (255, 255, 255))
            x = int((400 / 2) - 65)
            y = int((360 / 2) + 25)
            pos = (x, y)
            self.screen.blit(msg, pos)

            msg = self.font.render("s - move down", True, (255, 255, 255))
            x = int((400 / 2) - 65)
            y = int((380 / 2) + 50)
            pos = (x, y)
            self.screen.blit(msg, pos)

            msg = self.font.render("d - move right", True, (255, 255, 255))
            x = int((400 / 2) - 65)
            y = int((450 / 2) + 50)
            pos = (x, y)
            self.screen.blit(msg, pos)

            msg = self.font.render("up button - move up", True, (255, 255, 255))
            x = int((1200 / 2))
            y = int((260 / 2) + 50)
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("left button - move left", True, (255, 255, 255))
            x = int((1200 / 2) - 110)
            y = int((310 / 2) + 50)
            pos = (x, y)
            self.screen.blit(msg, pos)

            msg = self.font.render("down button - move down", True, (255, 255, 255))
            x = int((1200 / 2) - 110)
            y = int((380 / 2) + 50)
            pos = (x, y)
            self.screen.blit(msg, pos)

            msg = self.font.render("right button - move right", True, (255, 255, 255))
            x = int((1200 / 2) - 110)
            y = int((450 / 2) + 50)
            pos = (x, y)
            self.screen.blit(msg, pos)

            msg = self.second_font.render("PLAYER 1", True, (255, 0, 0))
            x = int((1200 / 2))
            y = int((250 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

        def Run(self):
            global mouse
            running = True
            while running:
                for event in pygame.event.get():
                    self.button1()
                    self.button2()
                    self.button3()
                    self.PAGE1_text()
                    pygame.display.update()
                    if event.type == QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == MOUSEBUTTONDOWN:
                        if 240 <= mouse[0] <= 240 + 150 and 700 <= mouse[1] <= 700 + 50:
                            PAGE4()
                            running = False

                        elif 440 <= mouse[0] <= 440 + 150 and 700 <= mouse[1] <= 700 + 50:
                            PAGE2()
                            running = False

                        elif 10 <= mouse[0] <= 10 + 100 and 10 <= mouse[1] <= 10 + 50:
                            main_menu()
                            running = False

                self.screen.fill(self.black)
                mouse = pygame.mouse.get_pos()
                if 240 <= mouse[0] <= 240 + 150 and 700 <= mouse[1] <= 700 + 50:
                    self.color = self.white
                else:
                    self.color = self.red

                if 440 <= mouse[0] <= 440 + 150 and 700 <= mouse[1] <= 700 + 50:
                    self.color2 = self.white
                else:
                    self.color2 = self.red

                if 10 <= mouse[0] <= 10 + 100 and 10 <= mouse[1] <= 10 + 50:
                    self.color3 = self.white
                else:
                    self.color3 = (0, 255, 255)

    class PAGE2:
        def __init__(self):
            pygame.init()
            res1 = (800, 800)
            self.black = (0, 0, 0)
            self.red = (255, 0, 0)
            self.white = (255, 255, 255)
            self.green = (155, 200, 155)
            self.color = self.red
            self.color2 = self.red
            self.screen = pygame.display.set_mode(res1)
            self.font = pygame.font.SysFont('bahnschrift', 20, bold=4)
            self.result_font = pygame.font.SysFont('bahnschrift', 40, bold=4)
            self.image_players = pygame.image.load("Assets/PLAYERS.png").convert_alpha()
            self.run()
            self.image()

        def button_text1(self):
            msg = self.font.render("PREVIOUS", True, (0, 0, 0))
            x = 260
            y = 710
            pos = x, y
            self.screen.blit(msg, pos)

        def button1(self):
            Rect1 = pygame.Rect(240, 700, 150, 50)
            pygame.draw.rect(self.screen, self.color, Rect1)

            self.button_text1()

        def button_text2(self):
            msg2 = self.font.render("NEXT", True, (0, 0, 0))
            x2 = 485
            y2 = 710
            pos2 = x2, y2
            self.screen.blit(msg2, pos2)

        def button2(self):

            Rect2 = pygame.Rect(440, 700, 150, 50)
            pygame.draw.rect(self.screen, self.color2, Rect2)

            self.button_text2()
            self.image()

        def PAGE2_text(self):
            msg = self.result_font.render("PLAYERS", True, self.green)
            x = int((800 / 2))
            y = int((100 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("- Each players are separated with 2 colors,", True, (255, 255, 255))
            x = int((800 / 2))
            y = int(450)
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("BLUE", True, (0, 0, 255))
            x = int((360 / 2))
            y = int(480)
            text_rect = (x, y)
            self.screen.blit(msg, text_rect)

            msg = self.font.render("for Player 2 and", True, (255, 255, 255))
            x = int((490 / 2))
            y = int(480)
            text_rect = (x, y)
            self.screen.blit(msg, text_rect)

            msg = self.font.render("RED", True, (255, 0, 0))
            x = int(428)
            y = int(480)
            text_rect = (x, y)
            self.screen.blit(msg, text_rect)

            msg = self.font.render("for Player 1.", True, (255, 255, 255))
            x = int(480)
            y = int(480)
            text_rect = (x, y)
            self.screen.blit(msg, text_rect)

        def image(self):

            self.image_players = pygame.transform.scale(self.image_players, (300, 300))
            self.screen.blit(self.image_players, (250, 100))

        def run(self):
            global mouse
            running = True
            while running:
                for event in pygame.event.get():
                    self.button1()
                    self.button2()
                    self.PAGE2_text()
                    pygame.display.update()
                    if event.type == QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == MOUSEBUTTONDOWN:
                        if 240 <= mouse[0] <= 240 + 150 and 700 <= mouse[1] <= 700 + 50:
                            PAGE1()
                            running = False

                        elif 440 <= mouse[0] <= 440 + 150 and 700 <= mouse[1] <= 700 + 50:
                            PAGE3()
                            running = False

                self.screen.fill(self.black)
                mouse = pygame.mouse.get_pos()
                if 240 <= mouse[0] <= 240 + 150 and 700 <= mouse[1] <= 700 + 50:
                    self.color = self.white
                else:
                    self.color = self.red

                if 440 <= mouse[0] <= 440 + 150 and 700 <= mouse[1] <= 700 + 50:
                    self.color2 = self.white
                else:
                    self.color2 = self.red

    class PAGE3:
        def __init__(self):
            pygame.init()
            res1 = (800, 800)
            self.black = (0, 0, 0)
            self.red = (255, 0, 0)
            self.white = (255, 255, 255)
            self.green = (155, 200, 155)
            self.color = self.red
            self.color2 = self.red
            self.screen = pygame.display.set_mode(res1)
            self.font = pygame.font.SysFont('bahnschrift', 15, bold=4)
            self.result_font = pygame.font.SysFont('bahnschrift', 40, bold=4)
            self.second_font = pygame.font.SysFont('bahnschrift', 30, bold=4)
            self.font2 = pygame.font.SysFont('bahnschrift', 20, bold=4)
            self.Run()

        def button_text1(self):
            msg = self.font2.render("PREVIOUS", True, (0, 0, 0))
            x = 260
            y = 710
            pos = x, y
            self.screen.blit(msg, pos)

        def button1(self):
            Rect1 = pygame.Rect(240, 700, 150, 50)
            pygame.draw.rect(self.screen, self.color, Rect1)

            self.button_text1()

        def button_text2(self):
            msg2 = self.font2.render("NEXT", True, (0, 0, 0))
            x2 = 485
            y2 = 710
            pos2 = x2, y2
            self.screen.blit(msg2, pos2)

        def button2(self):

            Rect2 = pygame.Rect(440, 700, 150, 50)
            pygame.draw.rect(self.screen, self.color2, Rect2)

            self.button_text2()

        def PAGE3_text(self):
            msg = self.result_font.render("HEALTH, STRENGTH & FOOD", True, self.green)
            x = int((800 / 2))
            y = int((100 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.second_font.render("HEALTH", True, (255, 255, 0))
            x = int((800 / 2))
            y = int((200 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("- Both PLAYERS will start with 3 HEALTH, PLAYERS will lose HEALTH", True,
                                   (255, 255, 255))
            x = int((800 / 2))
            y = int((300 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("if they collide on the corner of the screen or", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((350 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("if PLAYERS collide with each other,", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((400 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("and if a player HEALTH reaches to 0 the game will be over.", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((450 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.second_font.render("STRENGTH", True, (255, 255, 0))
            x = int((800 / 2))
            y = int((550 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("Both Players will start with 0 STRENGTH, if Players collide with each other,", True,
                                   (255, 255, 255))
            x = int((800 / 2))
            y = int((650 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("the Player with more strength will not lose HEALTH and will get an extra score",
                                   True, (255, 255, 255))
            x = int((800 / 2))
            y = int((700 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("and the Player with lesser STRENGTH will lose HEALTH and will not gain score.",
                                   True, (255, 255, 255))
            x = int((800 / 2))
            y = int((750 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("Both Players will lose HEALTH if they collide with equal amount of STRENGTH.", True,
                                   (255, 255, 255))
            x = int((800 / 2))
            y = int((800 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.second_font.render("FOOD", True, (255, 255, 0))
            x = int((800 / 2))
            y = int((900 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("This will randomly appear in the screen as an APPLE image", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((1000 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("if the PLAYER eats the food, their STRENGTH will increase by 1", True,
                                   (255, 255, 255))
            x = int((800 / 2))
            y = int((1050 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("and their score will increase by 1 or 2.", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((1100 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

        def Run(self):
            global mouse
            running = True
            while running:
                for event in pygame.event.get():
                    self.button1()
                    self.button2()
                    self.PAGE3_text()
                    pygame.display.update()
                    if event.type == QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == MOUSEBUTTONDOWN:
                        if 240 <= mouse[0] <= 240 + 150 and 700 <= mouse[1] <= 700 + 50:
                            PAGE2()
                            running = False

                        elif 440 <= mouse[0] <= 440 + 150 and 700 <= mouse[1] <= 700 + 50:
                            PAGE4()
                            running = False

                self.screen.fill(self.black)
                mouse = pygame.mouse.get_pos()
                if 240 <= mouse[0] <= 240 + 150 and 700 <= mouse[1] <= 700 + 50:
                    self.color = self.white
                else:
                    self.color = self.red

                if 440 <= mouse[0] <= 440 + 150 and 700 <= mouse[1] <= 700 + 50:
                    self.color2 = self.white
                else:
                    self.color2 = self.red

    class PAGE4:
        def __init__(self):
            pygame.init()
            res1 = (800, 800)
            self.black = (0, 0, 0)
            self.red = (255, 0, 0)
            self.white = (255, 255, 255)
            self.green = (155, 200, 155)
            self.color = self.red
            self.color2 = self.red
            self.screen = pygame.display.set_mode(res1)
            self.font = pygame.font.SysFont('bahnschrift', 20, bold=4)
            self.result_font = pygame.font.SysFont('bahnschrift', 40, bold=4)
            self.second_font = pygame.font.SysFont('bahnschrift', 30, bold=4)
            self.Run()

        def button_text1(self):
            msg = self.font.render("PREVIOUS", True, (0, 0, 0))
            x = 260
            y = 710
            pos = x, y
            self.screen.blit(msg, pos)

        def button1(self):
            Rect1 = pygame.Rect(240, 700, 150, 50)
            pygame.draw.rect(self.screen, self.color, Rect1)

            self.button_text1()

        def button_text2(self):
            msg2 = self.font.render("NEXT", True, (0, 0, 0))
            x2 = 485
            y2 = 710
            pos2 = x2, y2
            self.screen.blit(msg2, pos2)

        def button2(self):

            Rect2 = pygame.Rect(440, 700, 150, 50)
            pygame.draw.rect(self.screen, self.color2, Rect2)

            self.button_text2()

        def PAGE4_text(self):
            msg = self.result_font.render("COLLISION & SCORE", True, self.green)
            x = int((800 / 2))
            y = int((100 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.second_font.render("COLLISION", True, (255, 255, 0))
            x = int((800 / 2))
            y = int((200 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("- Everytime a player perform a collision, both players", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((300 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("will reset their position, length and strength, this", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((350 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("is made to ensure that the losing player have a chance", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((400 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("to catch up to the winning player.", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((450 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.second_font.render("SCORE", True, (255, 255, 0))
            x = int((800 / 2))
            y = int((550 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("- This will show the amount of points the player earned", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((650 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("through out the match, having the most score will not guarantee", True,
                                   (255, 255, 255))
            x = int((800 / 2))
            y = int((700 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

            msg = self.font.render("who will win the match.", True, (255, 255, 255))
            x = int((800 / 2))
            y = int((750 / 2))
            text_rect = msg.get_rect(center=(x, y))
            self.screen.blit(msg, text_rect)

        def Run(self):
            global mouse
            running = True
            while running:
                for event in pygame.event.get():
                    self.button1()
                    self.button2()
                    self.PAGE4_text()
                    pygame.display.update()
                    if event.type == QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == MOUSEBUTTONDOWN:
                        if 240 <= mouse[0] <= 240 + 150 and 700 <= mouse[1] <= 700 + 50:
                            PAGE3()
                            running = False

                        elif 440 <= mouse[0] <= 440 + 150 and 700 <= mouse[1] <= 700 + 50:
                            PAGE1()
                            running = False

                self.screen.fill(self.black)
                mouse = pygame.mouse.get_pos()
                if 240 <= mouse[0] <= 240 + 150 and 700 <= mouse[1] <= 700 + 50:
                    self.color = self.white
                else:
                    self.color = self.red

                if 440 <= mouse[0] <= 440 + 150 and 700 <= mouse[1] <= 700 + 50:
                    self.color2 = self.white
                else:
                    self.color2 = self.red

    pygame.init()
    res = (800, 800)
    screen = pygame.display.set_mode(res)
    run = True
    while run:
        for event in pygame.event.get():
            PAGE1()
            if event.type == QUIT:
                quit()
                sys.exit()
        screen.fill(0, 0, 0)

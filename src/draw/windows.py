import time
import pygame
from src.draw.my_font import FONT_BIG, FONT_MEDIUM, FONT_SMALL
from src.draw.build_maze_helper import BuildMaze


class pygamewindows:
    def __init__(self, width, height, title, config, mazes):
        self.config = config
        self.mazes = mazes
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        self.running = True
        pygame.display.set_caption(title)
        self.state = "menu"
        self.pause = False
        self.reset_timer = time.monotonic()
        self.lives = config.lives
        self.score = 0
        self.level = 1
        self.time_left = config.level_time_limit
        self.selected = 0
        self.menu_items = ["Start Game", "Highscores", "Instructions", "Exit"]
        self.center_menu_items = [345, 352, 343, 382]
        self.pos_ofbox = (265, 200)
        self.text_menucolor = (204, 198, 190)
        self.text_menupos = (140, 190)
        self.maze = BuildMaze(self.screen, self.mazes[0].maze)

        self.background_img = pygame.image.load("src/draw/menu_celeste.png")
        self.game_img = pygame.image.load("src/draw/game_celeste1.png")
        self.banner_img = pygame.image.load("src/draw/btn_unselected_celeste.png")
        self.banner_selected_img = pygame.image.load(
            "src/draw/btn_selected_celeste.png"
        )
        self.highscores_img = pygame.image.load("src/draw/highscores_celeste.png")
        self.instructions_img = pygame.image.load("src/draw/instructions_celeste.png")
        self.hud_img = pygame.image.load("src/draw/hud_celeste1.png")
        self.heart_img = pygame.image.load("src/draw/heart_celeste.png")
        self.pause_img = pygame.image.load("src/draw/pause_celeste.png")

    def start_new_game(self):
        self.state = "game"
        self.pause = False
        self.lives = self.config.lives
        self.score = 0
        self.level = 1
        self.time_left = self.config.level_time_limit
        self.reset_timer = time.monotonic()
        self.maze = BuildMaze(self.screen, self.mazes[0].maze)

    def draw_words(self, words, width, height, font, color):
        soft = ((color[0] + 36) // 2, (color[1] + 34) // 2, (color[2] + 62) // 2)
        more_soft = ((soft[0] + 36) // 2, (soft[1] + 34) // 2, (soft[2] + 62) // 2)
        x = width
        for letter in words:
            if letter == " ":
                x += 7
            elif letter in font:
                data_to_draw = font[letter]
                for row in range(len(data_to_draw)):
                    for col in range(len(data_to_draw[row])):
                        if data_to_draw[row][col] == "#":
                            self.screen.set_at(
                                (x + col + 1, row + height + 1), (20, 16, 34)
                            )
                            self.screen.set_at((x + col, row + height), color)
                        elif data_to_draw[row][col] == "+":
                            self.screen.set_at((x + col, row + height), soft)
                        elif data_to_draw[row][col] == ":":
                            self.screen.set_at((x + col, row + height), more_soft)
                x += len(data_to_draw[0]) + 1

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif (
                    event.type == pygame.KEYDOWN
                    and event.key == pygame.K_m
                    and self.state in ("game", "highscores", "instructions")
                ):
                    self.state = "menu"
                elif (
                    event.type == pygame.KEYDOWN
                    and event.key == pygame.K_DOWN
                    and self.state == "menu"
                ):
                    self.selected += 1
                    if self.selected > 3:
                        self.selected = 0
                elif (
                    event.type == pygame.KEYDOWN
                    and event.key == pygame.K_UP
                    and self.state == "menu"
                ):
                    self.selected -= 1
                    if self.selected < 0:
                        self.selected = 3
                elif (
                    event.type == pygame.KEYDOWN
                    and event.key == pygame.K_RETURN
                    and self.state == "menu"
                ):
                    if self.selected == 0:
                        self.start_new_game()
                    elif self.selected == 1:
                        self.state = "highscores"
                    elif self.selected == 2:
                        self.state = "instructions"
                    elif self.selected == 3:
                        self.running = False
                elif (
                    event.type == pygame.KEYDOWN
                    and event.key == pygame.K_p
                    and self.state == "game"
                ):
                    self.pause = not self.pause
                elif (
                    event.type == pygame.KEYDOWN
                    and event.key == pygame.K_n
                    and self.state == "game"
                ):
                    self.pause = False
                    self.level += 1
                    if self.level > len(self.mazes):
                        self.level = 1
                    self.time_left = self.config.level_time_limit
                    self.maze = BuildMaze(self.screen, self.mazes[self.level - 1].maze)
                    self.reset_timer = time.monotonic()

            self.screen.fill((0, 0, 0))
            if self.state == "menu":
                y = 0
                i = 0
                selected_item = 0
                self.screen.blit(self.background_img, (0, 0))
                for item in self.menu_items:
                    if i == self.selected:
                        self.screen.blit(
                            self.banner_selected_img,
                            (self.pos_ofbox[0], self.pos_ofbox[1] + y),
                        )
                        self.draw_words(
                            item,
                            self.center_menu_items[selected_item],
                            self.pos_ofbox[1] + y + 15,
                            FONT_MEDIUM,
                            (182, 178, 180),
                        )
                    else:
                        self.screen.blit(
                            self.banner_img, (self.pos_ofbox[0], self.pos_ofbox[1] + y)
                        )
                        self.draw_words(
                            item,
                            self.center_menu_items[selected_item],
                            self.pos_ofbox[1] + y + 15,
                            FONT_MEDIUM,
                            (134, 130, 144),
                        )
                    y = y + 70
                    i += 1
                    selected_item += 1
            elif self.state == "game":
                self.screen.blit(self.game_img, (0, 60))
                self.screen.blit(self.hud_img, (0, 0))
                self.maze.draw()
                if not self.pause:
                    now = time.monotonic()
                    if now - self.reset_timer >= 1:
                        if self.time_left > 0:
                            self.time_left -= 1
                        self.reset_timer = now
                else:
                    self.reset_timer = time.monotonic()
                for i in range(self.lives):
                    self.screen.blit(self.heart_img, (136 + i * 24, 20))

                label_color = (142, 134, 140)
                value_color = (186, 178, 168)
                N_P_color = (178, 164, 142)
                N_P_hint_color = (144, 134, 130)

                self.draw_words("Score:", 246, 24, FONT_SMALL, label_color)
                self.draw_words(f"{self.score}", 301, 24, FONT_SMALL, value_color)
                self.draw_words("Lvl:", 354, 24, FONT_SMALL, label_color)
                self.draw_words(f"{self.level}", 388, 24, FONT_SMALL, value_color)

                if self.time_left <= 10:
                    time_color = (198, 115, 113)
                else:
                    time_color = (188, 164, 124)
                if self.time_left < 10:
                    time_x = 455
                elif self.time_left < 100:
                    time_x = 450
                elif self.time_left < 1000:
                    time_x = 445
                else:
                    time_x = 440
                self.draw_words(
                    f"{self.time_left}s", time_x, 24, FONT_SMALL, time_color
                )

                self.draw_words("P:", 532, 24, FONT_SMALL, N_P_color)
                if self.pause:
                    self.draw_words("Play", 552, 24, FONT_SMALL, (188, 164, 124))
                else:
                    self.draw_words("Stop", 552, 24, FONT_SMALL, N_P_hint_color)
                self.draw_words("N:", 606, 24, FONT_SMALL, N_P_color)
                self.draw_words("Next", 627, 24, FONT_SMALL, N_P_hint_color)

                if self.pause:
                    self.screen.blit(self.pause_img, (218, 284))
                    self.draw_words("Paused", 356, 326, FONT_BIG, (202, 180, 140))
                    self.draw_words("P", 348, 398, FONT_MEDIUM, (204, 184, 150))
                    self.draw_words("- Resume", 367, 398, FONT_MEDIUM, (192, 186, 178))
                    self.draw_words("N", 335, 446, FONT_MEDIUM, (204, 184, 150))
                    self.draw_words(
                        "- Next Level", 355, 446, FONT_MEDIUM, (192, 186, 178)
                    )
                    self.draw_words("M", 332, 494, FONT_MEDIUM, (204, 184, 150))
                    self.draw_words(
                        "- Main Menu", 354, 494, FONT_MEDIUM, (192, 186, 178)
                    )

            elif self.state == "highscores":
                self.screen.blit(self.highscores_img, (0, 0))
                self.draw_words("HIGHSCORES", 302, 130, FONT_BIG, (208, 184, 138))
                self.draw_words(
                    "highscores (Press M) test",
                    self.text_menupos[0],
                    self.text_menupos[1],
                    FONT_MEDIUM,
                    self.text_menucolor,
                )
            elif self.state == "instructions":
                self.screen.blit(self.instructions_img, (0, 0))
                self.draw_words("INSTRUCTIONS", 276, 180, FONT_BIG, (208, 184, 138))
                self.draw_words(
                    "instructions (Press M) test",
                    self.text_menupos[0],
                    240,
                    FONT_MEDIUM,
                    self.text_menucolor,
                )

            pygame.display.flip()
            time.sleep(1 / 60)
        pygame.quit()

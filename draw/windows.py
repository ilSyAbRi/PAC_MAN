import pygame
from my_font import FONT_SMALL, FONT_MEDIUM, FONT_BIG

class pygamewindows:
    def __init__(self, width, height, title):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        self.running = True
        pygame.display.set_caption(title)
        self.front = pygame.font.Font(None, 24)
        self.state = "menu"
        self.stopped = False
        self.lives = 3
        self.score = 0
        self.level = 1
        self.time_left = 90
        self.menu_items = ["1 - Start Game", "2 - Highscores", "3 - Instructions", "4 - Exit"]
        self.pos_ofbox = (265, 200)
        self.text_menucolor = (204, 198, 190)
        self.text_menupos = (140, 190)

        self.background_img = pygame.image.load("menu_celeste.png")
        self.game_img = pygame.image.load("game_celeste1.png")
        self.banner_img = pygame.image.load("btn_celeste.png")
        self.highscores_img = pygame.image.load("highscores_celeste.png")
        self.instructions_img = pygame.image.load("instructions_celeste.png")
        self.hud_img = pygame.image.load("hud_celeste1.png")
        self.heart_img = pygame.image.load("heart_celeste.png")

    def draw_words(self,words, width, height, font, color):
        soft = ((color[0] + 36) // 2, (color[1] + 34) // 2, (color[2] + 62) // 2)
        whisper = ((soft[0] + 36) // 2, (soft[1] + 34) // 2, (soft[2] + 62) // 2)
        x = width
        for letter in words:
            if letter == " ":
                x += 7
            elif letter in font:
                data_to_draw = font[letter]
                for row in range(len(data_to_draw)):
                    for col in range(len(data_to_draw[row])):
                        if data_to_draw[row][col] == "#":
                            self.screen.set_at((x + col + 1, row + height + 1), (20, 16, 34))
                            self.screen.set_at((x + col, row + height), color)
                        elif data_to_draw[row][col] == "+":
                            self.screen.set_at((x + col, row + height), soft)
                        elif data_to_draw[row][col] == ":":
                            self.screen.set_at((x + col, row + height), whisper)
                x += len(data_to_draw[0]) + 1

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.state = "game"
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                    self.state = "menu"
                    self.stopped = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_1 and self.state == "menu":
                    self.state = "game"
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_2 and self.state == "menu":
                    self.state = "highscores"
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_3 and self.state == "menu":
                    self.state = "instructions"
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_4 and self.state == "menu":
                    self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_p and self.state == "game":
                    self.stopped = not self.stopped
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_n and self.state == "game":
                    self.stopped = False
                    self.level += 1
                    self.time_left = 90

            self.screen.fill((0, 0, 0))
            if self.state == "menu":
                y = 0
                self.screen.blit(self.background_img, (0, 0))
                for item in self.menu_items:
                    self.screen.blit(self.banner_img, (self.pos_ofbox[0], self.pos_ofbox[1] + y))
                    self.draw_words(item, self.pos_ofbox[0] + 62, self.pos_ofbox[1] + y + 15, FONT_MEDIUM, self.text_menucolor)
                    y = y + 70
            elif self.state == "game":
                self.screen.blit(self.game_img, (0, 60))
                self.screen.blit(self.hud_img, (0, 0))
                for i in range(self.lives):
                    self.screen.blit(self.heart_img, (136 + i * 24, 20))

                self.draw_words(f"Score: {self.score}   Lvl: {self.level}", 242, 24, FONT_SMALL, (192, 190, 196))
                self.draw_words(f"{self.time_left}s", 448, 24, FONT_SMALL, (208, 184, 138))
                self.draw_words("P: Stop   N: Next", 532, 24, FONT_SMALL, (154, 168, 184))

            elif self.state == "highscores":
                self.screen.blit(self.highscores_img, (0, 0))
                self.draw_words("HIGHSCORES", 302, 130, FONT_BIG, (208, 184, 138))
                self.draw_words("highscores (Press M) test", self.text_menupos[0], self.text_menupos[1], FONT_MEDIUM, self.text_menucolor)
            elif self.state == "instructions":
                self.screen.blit(self.instructions_img, (0, 0))
                self.draw_words("INSTRUCTIONS", 276, 180, FONT_BIG, (208, 184, 138))
                self.draw_words("instructions (Press M) test", self.text_menupos[0], 240, FONT_MEDIUM, self.text_menucolor)

            pygame.display.flip()
        pygame.quit()


if __name__ == "__main__":
    win = pygamewindows(800, 800, "PAC_MAN")
    win.run()

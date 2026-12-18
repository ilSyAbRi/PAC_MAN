import pygame

class pygamewindows:
    def __init__(self, width, height, title):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        self.running = True
        pygame.display.set_caption(title)
        self.front = pygame.font.SysFont("nanumsquareround", 20, bold=True)
        self.state = "menu"
        self.stopped = False
        self.lives = 3
        self.score = 0
        self.level = 1
        self.time_left = 90
        self.menu_items = ["1 - Start Game", "2 - Highscores", "3 - Instructions", "4 - Exit"]
        size_ofbox = (270, 45)
        color_ofbox = (38, 36, 66)
        pos_ofbox = (265, 200)
        text_menucolor = (246, 238, 220)
        text_menupos = (140, 190)
        background_img = pygame.image.load("menu_celeste.png").convert()
        game_img = pygame.image.load("game_celeste1.png").convert()
        banner_img = pygame.image.load("btn_celeste.png").convert_alpha()
        highscores_img = pygame.image.load("highscores_celeste.png").convert()
        instructions_img = pygame.image.load("instructions_celeste.png").convert()
        hud_img = pygame.image.load("hud_celeste1.png").convert_alpha()
        heart_img = pygame.image.load("heart_celeste.png").convert_alpha()
        hud_font = pygame.font.SysFont("nanumsquareround", 16, bold=True)

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.running = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.state = "game"
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                    self.state = "menu"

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
            

            self.screen.fill("Black")
            if self.state == "menu":
                y = 0
                self.screen.blit(background_img,(0,0))
                for item in self.menu_items:
                    self.screen.blit(banner_img, (pos_ofbox[0], pos_ofbox[1] + y))

                    text_menu = self.front.render(item, True, text_menucolor)
                    self.screen.blit(text_menu, (pos_ofbox[0] + 22, pos_ofbox[1] + y + 11))
                    y = y + 70
            elif self.state == "game":
                self.screen.blit(game_img,(0,60)) 
                self.screen.blit(hud_img, (0, 0))
                for i in range(self.lives):
                    self.screen.blit(heart_img,(136 + i * 24 , 20))

                score_text = hud_font.render(f"Score: {self.score}     Lvl: {self.level}", True, (228, 224, 218))
                time_txt = hud_font.render(f"{self.time_left}s", True, (242, 216, 152))
                ctrl_txt = hud_font.render("P: Stop   N: Next", True, (202, 218, 226))

                self.screen.blit(score_text, (246, 21))
                self.screen.blit(time_txt, (442, 21))
                self.screen.blit(ctrl_txt, (532, 21))
            elif self.state == "highscores":
                self.screen.blit(highscores_img,(0,0)) 
                text_test = self.front.render("highscores (Pess M) test", True, text_menucolor)
                self.screen.blit(text_test, text_menupos)
            elif self.state == "instructions":
                self.screen.blit(instructions_img,(0,0)) 
                text_test = self.front.render("instructions (Press M) test", True, text_menucolor)
                self.screen.blit(text_test, text_menupos)
            pygame.display.flip()
        pygame.quit()

if __name__ == "__main__":
    win = pygamewindows(800,800,"PAC_MAN")


import pygame

class pygamewindows:
    def __init__(self, width, height, title):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        self.running = True
        pygame.display.set_caption(title)
        self.front = pygame.font.SysFont("monospace",24)
        self.state = "menu"
        size_ofbox = (200, 45)
        color_ofbox = (40, 80, 180)
        pos_ofbox  = (100, 120)
        text_imgcolor = (255, 255, 0)
        text_imgpos = (70, 80)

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
                
            self.screen.fill("Purple")
            if self.state == "menu":
                text_img = self.front.render("MENU(Press space)", True, text_imgcolor)
                self.screen.blit(text_img,text_imgpos)
            elif self.state == "game":
                text_img = self.front.render("GAME (Press M)", True, text_imgcolor)
                self.screen.blit(text_img, text_imgpos)
            box = pygame.Surface(size_ofbox)
            box.fill(color_ofbox)
            self.screen.blit(box, pos_ofbox)

            pygame.display.flip()
        pygame.quit()

if __name__ == "__main__":
    win = pygamewindows(800,800,"PAC_MAN")


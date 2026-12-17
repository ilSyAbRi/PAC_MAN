import pygame

class pygamewindows:
    def __init__(self, width, height, title):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        self.running = True

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.running = False
            self.screen.fill("Purple")
            pygame.display.flip()
        pygame.quit()

if __name__ == "__main__":
    win = pygamewindows(400,400,"PAC_MAN")

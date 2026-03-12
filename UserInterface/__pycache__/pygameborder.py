import pygameborder


def draw(self, screen):

    if self.visible:

        # draw menu background
        pygame.draw.rect(screen, (200, 200, 200), self.rect)

        # draw border
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 3)

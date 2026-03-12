def drawText(self, screen, text, x, y):

    text_surface = self.font.render(text, True, (0,0,0))
    screen.blit(text_surface, (x,y))
  

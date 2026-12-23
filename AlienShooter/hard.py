import pygame.font




class Hard:
   def __init__(self, ai_game, msg):
       """Initialize Mard attributes."""
       self.screen = ai_game.screen
       self.screen_rect = self.screen.get_rect()




       self.width, self.height = 200, 50
       self.Hard_color = (135, 0, 0)
       self.text_color = (255, 255, 255)
       self.font = pygame.font.SysFont(None, 48)


       self.rect = pygame.Rect(850, 550, self.width, self.height)




       self._prep_msg(msg)




   def _prep_msg(self, msg):
       """Turn msg into a rendered image and center text on the button."""
       self.msg_image = self.font.render(msg, True, self.text_color,
                   self.Hard_color)
       self.msg_image_rect = self.msg_image.get_rect()
       self.msg_image_rect.center = self.rect.center


   def draw_Hard(self):
       """Draw blank Hard and then draw message."""
       self.screen.fill(self.Hard_color, self.rect)
       self.screen.blit(self.msg_image, self.msg_image_rect)

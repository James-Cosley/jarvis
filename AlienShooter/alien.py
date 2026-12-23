import pygame




from pygame.sprite import Sprite








class Alien(Sprite):
   """A class to represent a single alien in the fleet."""




   def __init__(self, ai_game):
       """initalize the alien and set its starting position."""
       super().__init__()
       self.screen = ai_game.screen








       self.image = pygame.image.load("images/alien.bmp")
       self.rect = self.image.get_rect()




       self.rect.x = self.rect.width
       self.rect.y= self.rect.height




       self.x = float(self.rect.x)
       self.y = float(self.rect.y)
       self.settings = ai_game.settings


   def check_edges(self):
       self.screen_rect = self.screen.get_rect()
       return (self.rect.right >= self.screen_rect.right) or (self.rect.left <= 0)
  
   def update(self):
       """move the alien to the right""" 
       self.x += self.settings.alien_speed * self.settings.fleet_direction
       self.rect.x = self.x




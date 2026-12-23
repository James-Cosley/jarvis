from scoreboard import Scoreboard
from pathlib import Path
import json


class GameStats:
   def __init__(self, ai_game):
       self.settings = ai_game.settings
       self.scoreboard = Scoreboard
       self.path = Path("high_score_easy.json")
       self.path_2 = Path("high_score_med.json")
       self.path_3 = Path("high_score_hard.json")
       self.reset_stats()
      




   def reset_stats(self):
       self.ships_left = self.settings.ship_limit
       self.score_easy = 0
       self.score_med = 0
       self.score_hard = 0
       self.level = 1
       self.high_score_easy = json.loads(self.path.read_text())
       self.high_score_med = json.loads(self.path_2.read_text())       
       self.high_score_hard = json.loads(self.path_3.read_text())  



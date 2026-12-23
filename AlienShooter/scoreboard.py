import pygame.font
from pathlib import Path
import json


class Scoreboard:

    def __init__(self, ai_game):
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        self.text_color = (150, 150, 150)
        self.font = pygame.font.SysFont(None, 48)

        self.prep_score_easy()
        self.prep_score_med()
        self.prep_score_hard()
        self.prep_high_score_easy()
        self.prep_high_score_med()
        self.prep_high_score_hard()

    def prep_score_easy(self):
        rounded_score_easy = round(self.stats.score_easy, -1)
        score_easy_str = f"{rounded_score_easy:,}"
        self.score_easy_image = self.font.render(
            score_easy_str, True, self.text_color, self.settings.bg_color
        )

        self.score_easy_rect = self.score_easy_image.get_rect()
        self.score_easy_rect.left = 20
        self.score_easy_rect.top = 20

    def prep_score_med(self):
        rounded_score_med = round(self.stats.score_med, -1)
        score_med_str = f"{rounded_score_med:,}"
        self.score_med_image = self.font.render(
            score_med_str, True, self.text_color, self.settings.bg_color
        )

        self.score_med_rect = self.score_med_image.get_rect()
        self.score_med_rect.left = 20
        self.score_med_rect.top = 20

    def prep_score_hard(self):
        rounded_score_hard = round(self.stats.score_hard, -1)
        score_hard_str = f"{rounded_score_hard:,}"
        self.score_hard_image = self.font.render(
            score_hard_str, True, self.text_color, self.settings.bg_color
        )

        self.score_hard_rect = self.score_hard_image.get_rect()
        self.score_hard_rect.left = 20
        self.score_hard_rect.top = 20

    def prep_high_score_easy(self):
        high_score_easy = round(self.stats.high_score_easy, -1)
        high_score_easy_str = f"{high_score_easy:,}"
        self.high_score_easy_image = self.font.render(
            high_score_easy_str, True, self.text_color, self.settings.bg_color
        )

        self.high_score_easy_rect = self.high_score_easy_image.get_rect()
        self.high_score_easy_rect.centerx = self.screen_rect.centerx
        self.high_score_easy_rect.top = 20

    def prep_high_score_med(self):
        high_score_med = round(self.stats.high_score_med, -1)
        high_score_med_str = f"{high_score_med:,}"
        self.high_score_med_image = self.font.render(
            high_score_med_str, True, self.text_color, self.settings.bg_color
        )

        self.high_score_med_rect = self.high_score_med_image.get_rect()
        self.high_score_med_rect.centerx = self.screen_rect.centerx
        self.high_score_med_rect.top = 20

    def prep_high_score_hard(self):
        high_score_hard = round(self.stats.high_score_hard, -1)
        high_score_hard_str = f"{high_score_hard:,}"
        self.high_score_hard_image = self.font.render(
            high_score_hard_str, True, self.text_color, self.settings.bg_color
        )

        self.high_score_hard_rect = self.high_score_hard_image.get_rect()
        self.high_score_hard_rect.centerx = self.screen_rect.centerx
        self.high_score_hard_rect.top = 20

    def show_score_easy(self):
        self.screen.blit(self.score_easy_image, self.score_easy_rect)
        self.screen.blit(self.high_score_easy_image, self.high_score_easy_rect)

    def show_score_med(self):
        self.screen.blit(self.score_med_image, self.score_med_rect)
        self.screen.blit(self.high_score_med_image, self.high_score_med_rect)

    def show_score_hard(self):
        self.screen.blit(self.score_hard_image, self.score_hard_rect)
        self.screen.blit(self.high_score_hard_image, self.high_score_hard_rect)

    def check_high_score_easy(self):
        if self.stats.score_easy > self.stats.high_score_easy:
            self.stats.high_score_easy = self.stats.score_easy
            self.prep_high_score_easy()
            path = Path("high_score_easy.json")
            contents = json.dumps(self.stats.score_easy)
            path.write_text(contents)

    def check_high_score_med(self):
        if self.stats.score_med > self.stats.high_score_med:
            self.stats.high_score_med = self.stats.score_med
            self.prep_high_score_med()
            path = Path("high_score_med.json")
            contents = json.dumps(self.stats.score_med)
            path.write_text(contents)

    def check_high_score_hard(self):
        if self.stats.score_hard > self.stats.high_score_hard:
            self.stats.high_score_hard = self.stats.score_hard
            self.prep_high_score_hard()
            path = Path("high_score_hard.json")
            contents = json.dumps(self.stats.score_hard)
            path.write_text(contents)

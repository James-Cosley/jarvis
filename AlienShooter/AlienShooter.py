import sys
from time import sleep
from pathlib import Path
import pygame
from easy import Easy
from med import Med
from game_over import Game_over
from hard import Hard
from settings import Settings
from ship import Ship
from alien import Alien
from bullet import Bullet
from game_stats import GameStats
from scoreboard import Scoreboard


class AlienInvasion:

    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.game_active = False
        self.game_over = False
        self.difficulty = None
        

        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_length = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion")

        pygame.mixer.init()
        base_path = Path(__file__).parent
        self.sound_effect = pygame.mixer.Sound(
            base_path / 'sounds' / '064-laser-thum_hYpSdXS.mp3'
        )
        self.sound_effect.set_volume(0.08)

        self.sound_effect2 = pygame.mixer.Sound(
            base_path / 'sounds' / 'daviddumaisaudio-large-underwater-explosion-190270.mp3'
        )
        self.sound_effect2.set_volume(0.28)

        self.game_over_banner = Game_over(self, "Game Over")
        self.play_easy = Easy(self, "Easy")
        self.play_med = Med(self, "Med")
        self.play_hard = Hard(self, "Hard")

        self.ship = Ship(self)
        self.stats = GameStats(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.sb = Scoreboard(self)

        self._create_fleet()

    def _check_play_easy(self, mouse_pos):
        easy_clicked = self.play_easy.rect.collidepoint(mouse_pos)
        if easy_clicked and not self.game_active:
            self.difficulty = "easy"
            self.settings.initialize_dynamic_settings()
            self.settings.alien_speed = 1
            self.settings.ship_speed = 7
            self.settings.bullet_speed = 5
            self.settings.bullets_allowed = 15

            self._start_new_game()
            self.sb.prep_score_easy()
            self.sb.prep_high_score_easy()

    def _check_play_med(self, mouse_pos):
        med_clicked = self.play_med.rect.collidepoint(mouse_pos)
        if med_clicked and not self.game_active:
            self.difficulty = "med"
            self.settings.initialize_dynamic_settings()
            self.settings.alien_speed = 2
            self.settings.ship_speed = 7
            self.settings.bullet_speed = 6
            self.settings.bullets_allowed = 5

            self._start_new_game()
            self.sb.prep_score_med()
            self.sb.prep_high_score_med()

    def _check_play_hard(self, mouse_pos):
        hard_clicked = self.play_hard.rect.collidepoint(mouse_pos)
        if hard_clicked and not self.game_active:
            self.difficulty = "hard"
            self.settings.initialize_dynamic_settings()
            self.settings.alien_speed = 3
            self.settings.ship_speed = 7
            self.settings.bullet_speed = 6
            self.settings.bullets_allowed = 3

            self._start_new_game()
            self.sb.prep_score_hard()
            self.sb.prep_high_score_hard()

    def _check_game_over_click(self, mouse_pos):
        game_over_clicked = self.game_over_banner.rect.collidepoint(mouse_pos)
        if game_over_clicked and self.game_over:
            self.game_over = False


    def _start_new_game(self):
        self.game_active = True
        self.game_over = False
        self.stats.reset_stats()
        self.bullets.empty()
        self.aliens.empty()
        self._create_fleet()
        self.ship._center_ship()
        pygame.mouse.set_visible(False)

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_easy(mouse_pos)
                if self.game_over:
                    self._check_game_over_click(mouse_pos)
                self._check_play_med(mouse_pos)
                self._check_play_hard(mouse_pos)

    def _keydown_events(self, event):
        if event.key == pygame.K_k:
            self.ship.moving_right = True
        elif event.key == pygame.K_j:
            self.ship.moving_left = True
        elif event.key == pygame.K_f:
            self._fire_bullet()
        elif event.key == pygame.K_ESCAPE:
            sys.exit()

    def _keyup_events(self, event):
        if event.key == pygame.K_k:
            self.ship.moving_right = False
        elif event.key == pygame.K_j:
            self.ship.moving_left = False

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self.sound_effect.play()

    def _update_bullets(self):
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )
        if collisions:
            for aliens_hit in collisions.values():
                points = self.settings.alien_points * len(aliens_hit)
                if self.difficulty == "easy":
                    self.stats.score_easy += points
                    self.sb.prep_score_easy()
                    self.sb.check_high_score_easy()
                elif self.difficulty == "med":
                    self.stats.score_med += points
                    self.sb.prep_score_med()
                    self.sb.check_high_score_med()
                elif self.difficulty == "hard":
                    self.stats.score_hard += points
                    self.sb.prep_score_hard()
                    self.sb.check_high_score_hard()

        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()

    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self.sound_effect2.play()
            self._ship_hit()
        self._check_aliens_bottom()

    def _ship_hit(self):
        if self.stats.ships_left == 0:
            self.stats.ships_left -= 1
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship._center_ship()
            sleep(2)
        else:
            self.game_active = False
            self.game_over = True
            pygame.mouse.set_visible(True)

    def _check_aliens_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_length:
                self.sound_effect2.play()
                self._ship_hit()
                break

    def _create_fleet(self):
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_length - 3 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            current_x = alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()

        if self.game_active:
            if self.difficulty == "easy":
                self.sb.show_score_easy()
            elif self.difficulty == "med":
                self.sb.show_score_med()
            elif self.difficulty == "hard":
                self.sb.show_score_hard()

        self.aliens.draw(self.screen)

        if not self.game_active:
            if self.game_over:
                self.game_over_banner.draw_Game_over()
            else:
                self.play_easy.draw_Easy()
                self.play_med.draw_Med()
                self.play_hard.draw_Hard()

        pygame.display.flip()

    def run_game(self):
        while True:
            self._check_events()
            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(60)


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()

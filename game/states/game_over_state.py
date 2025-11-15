"""
Game Over State - End game screen
"""

import pygame

class GameOverState:
    """Game over state"""
    
    def __init__(self, game_manager):
        self.game_manager = game_manager
        self.config = game_manager.config
        self.screen = game_manager.screen
        self.sound_manager = game_manager.sound_manager
        self.tts_manager = game_manager.tts_manager
        self.input_manager = game_manager.input_manager
        self.lang = game_manager.language_manager
        
        # Fonts
        self.title_font = pygame.font.Font(None, 100)
        self.info_font = pygame.font.Font(None, 50)
    
    def enter(self):
        """Called when entering this state"""
        pygame.mouse.set_visible(True)
        self.sound_manager.play_game_over()
        self.tts_manager.speak(self.lang.get('tts_game_over'))
    
    def exit(self):
        """Called when exiting this state"""
        pygame.mouse.set_visible(False)
    
    def update(self, events):
        """Update game over state"""
        # Update input manager
        self.input_manager.update(self.config.SCREEN_WIDTH, self.config.SCREEN_HEIGHT)
        
        # Check for select to return to menu
        if self.input_manager.is_select_pressed(events):
            self.game_manager.change_state('menu')
        
        # Check for quit
        if self.input_manager.is_back_pressed(events):
            pygame.event.post(pygame.event.Event(pygame.QUIT))
    
    def draw(self):
        """Draw game over screen"""
        # Background
        self.screen.fill(self.config.DARK_GRAY)
        
        # Game Over title
        title = self.title_font.render(self.lang.get('game_over'), True, self.config.RED)
        title_rect = title.get_rect(center=(self.config.SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        # Stats
        stats = [
            f"{self.lang.get('final_score')}: {self.game_manager.score}",
            f"{self.lang.get('level_reached')}: {self.game_manager.level}",
            f"{self.lang.get('words_completed')}: {self.game_manager.words_completed}",
        ]
        
        y_pos = 300
        for stat in stats:
            text = self.info_font.render(stat, True, self.config.WHITE)
            text_rect = text.get_rect(center=(self.config.SCREEN_WIDTH // 2, y_pos))
            self.screen.blit(text, text_rect)
            y_pos += 70
        
        # Instructions
        instructions = [
            "",
            self.lang.get('press_enter'),
            self.lang.get('press_esc')
        ]
        
        y_pos = 520
        for instruction in instructions:
            text = self.info_font.render(instruction, True, self.config.LIGHT_BLUE)
            text_rect = text.get_rect(center=(self.config.SCREEN_WIDTH // 2, y_pos))
            self.screen.blit(text, text_rect)
            y_pos += 50

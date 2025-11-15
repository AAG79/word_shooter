"""
Menu State - Main menu screen
"""

import pygame

class MenuState:
    """Main menu state"""
    
    def __init__(self, game_manager):
        self.game_manager = game_manager
        self.config = game_manager.config
        self.screen = game_manager.screen
        self.sound_manager = game_manager.sound_manager
        self.tts_manager = game_manager.tts_manager
        self.input_manager = game_manager.input_manager
        self.lang = game_manager.language_manager
        
        # Menu options
        self.selected_difficulty = 0
        self.difficulties = ['easy', 'medium', 'hard']
        self.difficulty_names = [self.lang.get('easy'), self.lang.get('medium'), self.lang.get('hard')]
        
        # Input debounce
        self.last_direction = 0
        self.direction_cooldown = 0
        
        # Fonts
        self.title_font = pygame.font.Font(None, 100)
        self.menu_font = pygame.font.Font(None, 60)
        self.info_font = pygame.font.Font(None, 40)
    
    def update_difficulty_names(self):
        """Update difficulty names based on current language"""
        self.difficulty_names = [self.lang.get('easy'), self.lang.get('medium'), self.lang.get('hard')]
    
    def enter(self):
        """Called when entering this state"""
        pygame.mouse.set_visible(True)
    
    def exit(self):
        """Called when exiting this state"""
        pygame.mouse.set_visible(False)
    
    def update(self, events):
        """Update menu state"""
        # Update input manager
        self.input_manager.update(self.config.SCREEN_WIDTH, self.config.SCREEN_HEIGHT)
        
        # Update cooldown
        if self.direction_cooldown > 0:
            self.direction_cooldown -= 1
        
        # Check for language toggle (L key)
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_l:
                    self.lang.toggle_language()
                    self.update_difficulty_names()
                    self.sound_manager.play_tick()
        
        # Get direction from input manager
        direction = self.input_manager.get_menu_direction(events)
        
        # Apply direction with debounce
        if direction != 0 and self.direction_cooldown == 0:
            self.selected_difficulty = (self.selected_difficulty + direction) % len(self.difficulties)
            self.sound_manager.play_tick()
            self.direction_cooldown = 15  # Prevent rapid changes
        
        # Check for select
        if self.input_manager.is_select_pressed(events):
            self.start_game()
        
        # Check for quit (ESC or back button)
        if self.input_manager.is_back_pressed(events):
            pygame.event.post(pygame.event.Event(pygame.QUIT))
    
    def start_game(self):
        """Start the game with selected difficulty"""
        difficulty = self.difficulties[self.selected_difficulty]
        self.sound_manager.play_shoot()
        self.game_manager.start_game(difficulty)
    
    def draw(self):
        """Draw menu"""
        # Background
        self.screen.fill(self.config.DARK_GRAY)
        
        # Title
        title = self.title_font.render(self.lang.get('title'), True, self.config.YELLOW)
        title_rect = title.get_rect(center=(self.config.SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)
        
        # Subtitle
        subtitle = self.info_font.render(self.lang.get('subtitle'), True, self.config.WHITE)
        subtitle_rect = subtitle.get_rect(center=(self.config.SCREEN_WIDTH // 2, 180))
        self.screen.blit(subtitle, subtitle_rect)
        
        # Difficulty selection
        y_pos = 300
        for i, name in enumerate(self.difficulty_names):
            if i == self.selected_difficulty:
                color = self.config.YELLOW
                prefix = "► "
            else:
                color = self.config.WHITE
                prefix = "  "
            
            text = self.menu_font.render(f"{prefix}{name}", True, color)
            text_rect = text.get_rect(center=(self.config.SCREEN_WIDTH // 2, y_pos))
            self.screen.blit(text, text_rect)
            y_pos += 80
        
        # Instructions
        instructions = [
            self.lang.get('use_mouse'),
            self.lang.get('click_shoot'),
            self.lang.get('spell_order'),
            "",
        ]
        
        # Add joystick status
        if self.input_manager.has_joystick():
            instructions.append(self.lang.get('joystick_connected'))
            instructions.append("")
        
        # Language info
        instructions.append(self.lang.get('language'))
        instructions.append("")
        
        instructions.extend([
            self.lang.get('start'),
            self.lang.get('quit')
        ])
        
        y_pos = 550
        for instruction in instructions:
            text = self.info_font.render(instruction, True, self.config.LIGHT_BLUE)
            text_rect = text.get_rect(center=(self.config.SCREEN_WIDTH // 2, y_pos))
            self.screen.blit(text, text_rect)
            y_pos += 35

"""
Play State - Main gameplay
"""

import pygame
import random
from game.entities.letter import LetterManager
from game.entities.crosshair import Crosshair
from utils.background_generator import BackgroundGenerator

class PlayState:
    """Main gameplay state"""
    
    def __init__(self, game_manager):
        self.game_manager = game_manager
        self.config = game_manager.config
        self.screen = game_manager.screen
        self.sound_manager = game_manager.sound_manager
        self.tts_manager = game_manager.tts_manager
        self.input_manager = game_manager.input_manager
        self.lang = game_manager.language_manager
        
        # Game objects
        self.letter_manager = LetterManager(self.config)
        self.crosshair = Crosshair(self.config, self.input_manager)
        
        # Current word tracking
        self.current_word = ""
        self.current_position = 0
        self.time_since_last_shot = 0
        self.time_since_last_reminder = 0  # Track time for letter reminders
        self.heartbeat_timer = 0  # Track time for heartbeat effect
        self.heartbeat_active = False
        
        # Used words tracking (to avoid repetition)
        self.used_words = set()
        self.available_words = []
        
        # Word completion
        self.word_complete_timer = 0
        self.loading_next_word = False
        
        # Fonts
        self.word_font = pygame.font.Font(None, 80)
        self.hud_font = pygame.font.Font(None, 40)
        self.small_font = pygame.font.Font(None, 30)
        self.big_font = pygame.font.Font(None, 300)  # For background word
        
        # Visual feedback
        self.feedback_text = ""
        self.feedback_timer = 0
        self.feedback_color = self.config.WHITE
        
        # Background landscape generator
        self.background_generator = BackgroundGenerator(
            self.config.SCREEN_WIDTH, 
            self.config.SCREEN_HEIGHT
        )
        self.landscape_background = None
        
        # Background word image
        self.background_word_surface = None
    
    def enter(self):
        """Called when entering this state"""
        pygame.mouse.set_visible(False)
        self.load_new_word()
    
    def exit(self):
        """Called when exiting this state"""
        pygame.mouse.set_visible(True)
    
    def load_new_word(self):
        """Load a new word to spell"""
        # Get word list for current difficulty and language
        if self.lang.is_italian():
            word_list = self.config.WORD_LISTS_ITALIAN[self.game_manager.difficulty]
        else:
            word_list = self.config.WORD_LISTS[self.game_manager.difficulty]
        
        # If available words list is empty or all words used, reset
        if not self.available_words:
            self.available_words = list(word_list)
            # Shuffle for randomness
            random.shuffle(self.available_words)
            # Clear used words when we cycle through all
            self.used_words.clear()
        
        # Select random word from available words
        self.current_word = self.available_words.pop()
        self.used_words.add(self.current_word)
        
        self.current_position = 0
        self.time_since_last_shot = 0
        self.time_since_last_reminder = 0
        self.heartbeat_timer = 0
        self.heartbeat_active = False
        
        # Create letters
        self.letter_manager.set_word(self.current_word)
        
        # Set TTS language to match game language
        self.tts_manager.set_language(self.lang.is_italian())
        
        # Announce word
        self.tts_manager.speak(f"{self.lang.get('tts_spell_word')}: {self.current_word}")
        
        # Generate new landscape background
        self.landscape_background = self.background_generator.generate_random_background()
        
        # Create background word image
        self._create_background_word_image()
        
        # Clear feedback
        self.feedback_text = ""
        self.feedback_timer = 0
        
        # Reset word complete state
        self.word_complete_timer = 0
        self.loading_next_word = False
    
    def update(self, events):
        """Update play state"""
        # Update input manager
        self.input_manager.update(self.config.SCREEN_WIDTH, self.config.SCREEN_HEIGHT)
        
        # Handle word complete timer
        if self.loading_next_word:
            self.word_complete_timer -= 1
            if self.word_complete_timer <= 0:
                self.load_new_word()
            return
        
        # Handle events
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.game_manager.change_state('menu')
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    self.handle_shot()
        
        # Handle joypad shoot button
        if self.input_manager.is_shoot_pressed():
            self.handle_shot()
        
        # Handle back button on joypad
        if self.input_manager.is_back_pressed(events):
            self.game_manager.change_state('menu')
        
        # Update game objects
        self.crosshair.update()
        self.letter_manager.update()
        
        # Update time penalty - now 1 minute instead of 3 seconds
        self.time_since_last_shot += 1
        self.time_since_last_reminder += 1
        
        # ASSISTANCE: Slow down letters after 10 seconds to help struggling players
        slowdown_threshold = 600  # 10 seconds at 60 FPS
        if self.time_since_last_shot >= slowdown_threshold:
            # Progressive slowdown: 100% → 70% → 50% → 30%
            if self.time_since_last_shot < slowdown_threshold + 300:  # 10-15 seconds
                self.letter_manager.apply_slowdown(0.7)  # 70% speed
            elif self.time_since_last_shot < slowdown_threshold + 600:  # 15-20 seconds
                self.letter_manager.apply_slowdown(0.5)  # 50% speed
            else:  # 20+ seconds
                self.letter_manager.apply_slowdown(0.3)  # 30% speed
            
            # HEARTBEAT: Play heartbeat sound when player takes too long (10+ seconds)
            if not self.heartbeat_active:
                self.heartbeat_active = True
                self.heartbeat_timer = 0
            
            # Play heartbeat every 48 frames (~0.8 seconds at 60 FPS)
            self.heartbeat_timer += 1
            if self.heartbeat_timer >= 48:
                self.sound_manager.play_heartbeat()
                self.heartbeat_timer = 0
        else:
            self.letter_manager.apply_slowdown(1.0)  # Normal speed
            self.heartbeat_active = False
            self.heartbeat_timer = 0
        
        # ASSISTANCE: Check and respawn missing letters every 5 seconds
        if self.time_since_last_shot % 300 == 0 and self.time_since_last_shot > 0:  # Every 5 seconds
            respawned = self.letter_manager.check_and_respawn_missing_letters(self.current_position)
            if respawned:
                # Subtle feedback that help was provided
                self.show_feedback(f"+ {len(respawned)} ✨", self.config.CYAN)
        
        # Letter reminder every 10 seconds (in current language)
        if self.time_since_last_reminder >= self.config.LETTER_REMINDER_INTERVAL:
            # Set correct language before speaking
            self.tts_manager.set_language(self.lang.is_italian())
            # Announce the current letter to shoot
            target_letter = self.current_word[self.current_position]
            self.tts_manager.speak(target_letter)
            self.time_since_last_reminder = 0
        
        if self.time_since_last_shot >= self.config.TIME_PENALTY_THRESHOLD:
            if self.time_since_last_shot % 60 == 0:  # Every second
                self.game_manager.add_score(self.config.TIME_PENALTY)
                self.show_feedback(self.lang.get('too_slow'), self.config.ORANGE)
        
        # Update feedback
        if self.feedback_timer > 0:
            self.feedback_timer -= 1
    
    def handle_shot(self):
        """Handle player shooting"""
        if not self.crosshair.can_shoot():
            return
        
        # Shoot
        if self.crosshair.shoot():
            self.sound_manager.play_shoot()
            
            # Medium vibration on shoot
            self.input_manager.vibrate(0.6, 0.6, 100)  # Medium, 100ms
            
            # Check if hit a letter
            letter = self.letter_manager.get_letter_at(self.crosshair.x, self.crosshair.y)
            
            if letter:
                self.handle_letter_hit(letter)
            else:
                # Missed
                self.show_feedback(self.lang.get('missed'), self.config.WHITE)
    
    def handle_letter_hit(self, letter):
        """Handle hitting a letter"""
        # Get the target letter
        target_letter = self.current_word[self.current_position]
        
        # Check if correct
        if letter.char == target_letter:
            # Correct letter!
            self.letter_manager.remove_letter(letter)
            self.sound_manager.play_correct()
            self.tts_manager.speak_letter(letter.char)
            
            # Strong vibration for correct hit
            self.input_manager.vibrate(0.8, 0.8, 200)  # Strong, 200ms
            
            # Calculate score with time bonus
            time_bonus = max(0, self.config.TIME_BONUS_MAX - (self.time_since_last_shot // 10))
            points = self.config.POINTS_CORRECT + time_bonus
            self.game_manager.add_score(points)
            
            self.show_feedback(f"+{points}", self.config.GREEN)
            
            # Move to next letter
            self.current_position += 1
            self.time_since_last_shot = 0
            self.time_since_last_reminder = 0  # Reset reminder timer
            self.heartbeat_timer = 0
            self.heartbeat_active = False
            
            # Check if word complete
            if self.current_position >= len(self.current_word):
                self.word_complete()
        else:
            # Wrong letter
            self.letter_manager.remove_letter(letter)
            self.sound_manager.play_wrong()
            self.tts_manager.speak(self.lang.get('tts_wrong'))
            
            # Very strong vibration for wrong letter
            self.input_manager.vibrate(1.0, 0.3, 150)  # Maximum low, 150ms
            
            self.game_manager.add_score(self.config.POINTS_WRONG)
            self.show_feedback(f"{self.config.POINTS_WRONG}", self.config.RED)
            
            # Reset heartbeat on wrong shot too
            self.heartbeat_timer = 0
            self.heartbeat_active = False
    
    def word_complete(self):
        """Handle word completion"""
        self.sound_manager.play_complete()
        self.tts_manager.speak(self.lang.get('tts_word_complete'))
        
        # Celebratory vibration pattern (strong pulse effect)
        self.input_manager.vibrate(1.0, 1.0, 300)  # Maximum, 300ms
        
        # Add bonus points
        bonus = 200
        self.game_manager.add_score(bonus)
        self.show_feedback(f"{self.lang.get('word_complete')} +{bonus}", self.config.YELLOW)
        
        # Update game manager
        self.game_manager.word_completed()
        
        # Auto-load new word after 2 seconds
        self.loading_next_word = True
        self.word_complete_timer = 120  # 2 seconds at 60 FPS
    
    def show_feedback(self, text, color):
        """Show feedback text"""
        self.feedback_text = text
        self.feedback_color = color
        self.feedback_timer = 60  # 1 second at 60 FPS
    
    def _create_background_word_image(self):
        """Create large background image of the word to guess"""
        # Render word in huge font
        word_text = self.big_font.render(self.current_word, True, (40, 40, 40))
        
        # Create surface with alpha
        self.background_word_surface = pygame.Surface(
            (self.config.SCREEN_WIDTH, self.config.SCREEN_HEIGHT), 
            pygame.SRCALPHA
        )
        
        # Position word in center
        text_rect = word_text.get_rect(center=(
            self.config.SCREEN_WIDTH // 2,
            self.config.SCREEN_HEIGHT // 2
        ))
        
        # Make it very transparent
        word_text.set_alpha(30)
        
        # Blit to background surface
        self.background_word_surface.blit(word_text, text_rect)
    
    def draw(self):
        """Draw play state"""
        # Draw landscape background
        if self.landscape_background:
            self.screen.blit(self.landscape_background, (0, 0))
        else:
            self.screen.fill(self.config.DARK_GRAY)
        
        # Draw background word image
        if self.background_word_surface:
            self.screen.blit(self.background_word_surface, (0, 0))
        
        # Draw letters
        self.letter_manager.draw(self.screen)
        
        # Draw target word in center
        self.draw_target_word()
        
        # Draw HUD
        self.draw_hud()
        
        # Draw feedback
        if self.feedback_timer > 0:
            self.draw_feedback()
        
        # Draw crosshair
        self.crosshair.draw(self.screen)
    
    def draw_target_word(self):
        """Draw the target word with progress"""
        y_pos = self.config.SCREEN_HEIGHT // 2 - 50
        
        # Background box
        box_width = len(self.current_word) * 60 + 40
        box_height = 100
        box_x = self.config.SCREEN_WIDTH // 2 - box_width // 2
        box_y = y_pos - 20
        
        # Draw semi-transparent background
        bg_surface = pygame.Surface((box_width, box_height), pygame.SRCALPHA)
        pygame.draw.rect(bg_surface, (0, 0, 0, 180), 
                        (0, 0, box_width, box_height), border_radius=10)
        self.screen.blit(bg_surface, (box_x, box_y))
        
        # Draw border
        pygame.draw.rect(self.screen, self.config.YELLOW,
                        (box_x, box_y, box_width, box_height), 3, border_radius=10)
        
        # Draw each letter
        x_offset = self.config.SCREEN_WIDTH // 2 - (len(self.current_word) * 30)
        
        for i, char in enumerate(self.current_word):
            # Color based on progress
            if i < self.current_position:
                color = self.config.GREEN  # Already spelled
            elif i == self.current_position:
                color = self.config.YELLOW  # Current target
            else:
                color = self.config.WHITE  # Not yet spelled
            
            # Draw letter
            text = self.word_font.render(char, True, color)
            text_rect = text.get_rect(center=(x_offset + i * 60, y_pos + 30))
            self.screen.blit(text, text_rect)
    
    def draw_hud(self):
        """Draw HUD elements"""
        # Score
        score_text = self.hud_font.render(f"{self.lang.get('score')}: {self.game_manager.score}", True, self.config.WHITE)
        self.screen.blit(score_text, (20, 20))
        
        # Lives
        lives_text = self.hud_font.render(f"{self.lang.get('lives')}: {self.game_manager.lives}", True, self.config.RED)
        self.screen.blit(lives_text, (20, 60))
        
        # Level
        level_text = self.hud_font.render(f"{self.lang.get('level')}: {self.game_manager.level}", True, self.config.CYAN)
        level_rect = level_text.get_rect(topright=(self.config.SCREEN_WIDTH - 20, 20))
        self.screen.blit(level_text, level_rect)
        
        # Difficulty
        diff_text = self.small_font.render(f"({self.game_manager.difficulty.upper()})", True, self.config.WHITE)
        diff_rect = diff_text.get_rect(topright=(self.config.SCREEN_WIDTH - 20, 60))
        self.screen.blit(diff_text, diff_rect)
        
        # Progress
        progress_text = self.small_font.render(
            f"{self.lang.get('words')}: {self.game_manager.words_completed}/{self.config.WORDS_PER_LEVEL}",
            True, self.config.LIGHT_GREEN)
        progress_rect = progress_text.get_rect(topright=(self.config.SCREEN_WIDTH - 20, 90))
        self.screen.blit(progress_text, progress_rect)
        
        # Slowdown indicator (when active)
        slowdown_threshold = 600  # 10 seconds
        if self.time_since_last_shot >= slowdown_threshold:
            # Calculate slowdown percentage
            if self.time_since_last_shot < slowdown_threshold + 300:
                slowdown_text = "🐢 70%"
                color = (150, 200, 255)
            elif self.time_since_last_shot < slowdown_threshold + 600:
                slowdown_text = "🐢 50%"
                color = (100, 150, 255)
            else:
                slowdown_text = "🐢 30%"
                color = (50, 100, 255)
            
            slow_indicator = self.small_font.render(slowdown_text, True, color)
            slow_rect = slow_indicator.get_rect(topright=(self.config.SCREEN_WIDTH - 20, 120))
            # Background
            bg_surf = pygame.Surface((slow_indicator.get_width() + 10, slow_indicator.get_height() + 5), pygame.SRCALPHA)
            pygame.draw.rect(bg_surf, (0, 0, 0, 120), bg_surf.get_rect(), border_radius=5)
            self.screen.blit(bg_surf, (slow_rect.x - 5, slow_rect.y - 2))
            self.screen.blit(slow_indicator, slow_rect)
        
        # Theme indicator (small, subtle)
        theme_name = self.background_generator.get_theme_name().capitalize()
        theme_text = self.small_font.render(f"🌄 {theme_name}", True, (200, 200, 200))
        theme_rect = theme_text.get_rect(bottomleft=(20, self.config.SCREEN_HEIGHT - 10))
        # Semi-transparent background for theme text
        bg_surf = pygame.Surface((theme_text.get_width() + 10, theme_text.get_height() + 5), pygame.SRCALPHA)
        pygame.draw.rect(bg_surf, (0, 0, 0, 100), bg_surf.get_rect(), border_radius=5)
        self.screen.blit(bg_surf, (theme_rect.x - 5, theme_rect.y - 2))
        self.screen.blit(theme_text, theme_rect)
        
        # Instructions at bottom center
        instr = f"{self.lang.get('esc_menu')} | {self.lang.get('click_shoot_short')} | {self.lang.get('spell_in_order')}"
        instr_text = self.small_font.render(instr, True, self.config.LIGHT_BLUE)
        instr_rect = instr_text.get_rect(center=(self.config.SCREEN_WIDTH // 2, 
                                                  self.config.SCREEN_HEIGHT - 30))
        self.screen.blit(instr_text, instr_rect)
    
    def draw_feedback(self):
        """Draw feedback text"""
        # Fade effect
        alpha = int(255 * (self.feedback_timer / 60))
        
        # Create surface for text
        text = self.word_font.render(self.feedback_text, True, self.feedback_color)
        
        # Position
        text_rect = text.get_rect(center=(self.config.SCREEN_WIDTH // 2, 150))
        
        # Draw with fade
        temp_surface = pygame.Surface(text.get_size(), pygame.SRCALPHA)
        text.set_alpha(alpha)
        temp_surface.blit(text, (0, 0))
        self.screen.blit(temp_surface, text_rect)

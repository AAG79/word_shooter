"""
Attract State - Eye-catching demo screen when idle
"""

import pygame
import random
import math

class AttractState:
    """Attract screen state - displays when game is idle"""
    
    def __init__(self, game_manager):
        self.game_manager = game_manager
        self.config = game_manager.config
        self.screen = game_manager.screen
        self.sound_manager = game_manager.sound_manager
        self.tts_manager = game_manager.tts_manager
        self.input_manager = game_manager.input_manager
        self.lang = game_manager.language_manager
        
        # Animation timing
        self.timer = 0
        self.idle_timeout = 180  # 3 seconds before showing attract screen
        
        # Fonts
        self.title_font = pygame.font.Font(None, 120)
        self.subtitle_font = pygame.font.Font(None, 60)
        self.feature_font = pygame.font.Font(None, 50)
        self.small_font = pygame.font.Font(None, 40)
        self.letter_font = pygame.font.Font(None, 80)
        
        # Animated letters
        self.demo_letters = []
        self.demo_word = ""
        self.demo_word_index = 0
        self.demo_words = ['GATTO', 'SCUOLA', 'GELATO', 'SOLE', 'ARCOBALENO']
        
        # Color cycling
        self.color_offset = 0
        
        # Feature showcase
        self.features = []
        self.current_feature = 0
        self.feature_timer = 0
        self.feature_display_time = 120  # 2 seconds per feature
        
        # Pulse effect
        self.pulse = 0
        
        # Stars background
        self.stars = []
        for _ in range(50):
            self.stars.append({
                'x': random.randint(0, self.config.SCREEN_WIDTH),
                'y': random.randint(0, self.config.SCREEN_HEIGHT),
                'size': random.randint(1, 3),
                'speed': random.uniform(0.5, 2.0)
            })
    
    def enter(self):
        """Called when entering this state"""
        pygame.mouse.set_visible(True)
        self.timer = 0
        self._initialize_features()
        self._load_demo_word()
        
        # Start attract music
        self.sound_manager.play_attract_music()
        
        # Announce attract mode
        if random.random() < 0.3:  # 30% chance to speak
            self.tts_manager.set_language(self.lang.is_italian())
            self.tts_manager.speak(self.lang.get('title'))
    
    def exit(self):
        """Called when exiting this state"""
        # Stop attract music when leaving
        self.sound_manager.stop_attract_music()
    
    def _initialize_features(self):
        """Initialize feature list based on language"""
        self.features = [
            {
                'title': '🎯 ' + self.lang.get('title'),
                'subtitle': self.lang.get('subtitle'),
                'color': self.config.YELLOW
            },
            {
                'title': '🇮🇹 ' + (self.lang.get('italian_words') if self.lang.is_italian() else 'Italian Language'),
                'subtitle': '42 ' + self.lang.get('words').lower() + ' - GATTO, SCUOLA, GELATO...',
                'color': self.config.GREEN
            },
            {
                'title': '🗣️ ' + (self.lang.get('voice') if self.lang.is_italian() else 'Voice Guidance'),
                'subtitle': self.lang.get('tts_spell_word') if self.lang.is_italian() else 'Text-to-Speech in Italian',
                'color': self.config.CYAN
            },
            {
                'title': '🎮 ' + (self.lang.get('joypad') if self.lang.is_italian() else 'Gamepad Support'),
                'subtitle': self.lang.get('joystick_connected') if self.input_manager.has_joystick() else 'Keyboard & Mouse',
                'color': self.config.LIGHT_GREEN
            },
            {
                'title': '📚 ' + (self.lang.get('difficulty') if self.lang.is_italian() else 'Progressive Difficulty'),
                'subtitle': self.lang.get('easy') + ' → ' + self.lang.get('medium') + ' → ' + self.lang.get('hard'),
                'color': self.config.ORANGE
            }
        ]
    
    def _load_demo_word(self):
        """Load a demo word for animation"""
        self.demo_word = self.demo_words[self.demo_word_index]
        self.demo_word_index = (self.demo_word_index + 1) % len(self.demo_words)
        
        # Create animated letters
        self.demo_letters = []
        for i, char in enumerate(self.demo_word):
            self.demo_letters.append({
                'char': char,
                'x': self.config.SCREEN_WIDTH // 2 + (i - len(self.demo_word)/2) * 70,
                'y': 400,
                'target_y': 400,
                'offset': i * 10,
                'color_hue': i * 60
            })
    
    def update(self, events):
        """Update attract state"""
        # Update input manager
        self.input_manager.update(self.config.SCREEN_WIDTH, self.config.SCREEN_HEIGHT)
        
        # Check for any input to return to menu
        for event in events:
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                self.game_manager.change_state('menu')
                self.sound_manager.play_tick()
                return
        
        # Check joypad input
        if self.input_manager.is_any_button_pressed():
            self.game_manager.change_state('menu')
            self.sound_manager.play_tick()
            return
        
        # Update animations
        self.timer += 1
        self.pulse += 0.05
        self.color_offset += 1
        
        # Update stars
        for star in self.stars:
            star['y'] += star['speed']
            if star['y'] > self.config.SCREEN_HEIGHT:
                star['y'] = 0
                star['x'] = random.randint(0, self.config.SCREEN_WIDTH)
        
        # Update feature showcase
        self.feature_timer += 1
        if self.feature_timer >= self.feature_display_time:
            self.feature_timer = 0
            self.current_feature = (self.current_feature + 1) % len(self.features)
            if self.current_feature == 0:
                self._load_demo_word()  # New word when cycle restarts
        
        # Animate demo letters
        for i, letter in enumerate(self.demo_letters):
            # Floating effect
            letter['y'] = letter['target_y'] + math.sin(self.timer * 0.05 + letter['offset']) * 20
    
    def draw(self):
        """Draw attract screen"""
        # Background gradient effect
        self._draw_background()
        
        # Draw stars
        self._draw_stars()
        
        # Main title with pulse effect
        self._draw_title()
        
        # Demo word animation
        self._draw_demo_word()
        
        # Feature showcase
        self._draw_features()
        
        # Press any key prompt
        self._draw_prompt()
    
    def _draw_background(self):
        """Draw animated background"""
        # Base dark background
        self.screen.fill(self.config.DARK_GRAY)
        
        # Animated gradient circles
        for i in range(3):
            offset = self.timer * 0.5 + i * 120
            x = self.config.SCREEN_WIDTH // 2 + math.cos(offset * 0.01) * 200
            y = self.config.SCREEN_HEIGHT // 2 + math.sin(offset * 0.01) * 150
            
            # Create gradient circle
            for radius in range(150, 0, -10):
                alpha = int(5 * (radius / 150))
                color = (30 + i * 10, 30 + i * 10, 50 + i * 20, alpha)
                
                surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(surface, color, (radius, radius), radius)
                self.screen.blit(surface, (int(x - radius), int(y - radius)))
    
    def _draw_stars(self):
        """Draw moving stars"""
        for star in self.stars:
            alpha = int(255 * (star['size'] / 3))
            color = (255, 255, 255, alpha)
            pygame.draw.circle(self.screen, color[:3], (int(star['x']), int(star['y'])), star['size'])
    
    def _draw_title(self):
        """Draw pulsing title"""
        # Pulse effect
        scale = 1.0 + math.sin(self.pulse) * 0.05
        
        # Main title
        title_text = self.lang.get('title')
        title = self.title_font.render(title_text, True, self.config.YELLOW)
        
        # Scale effect (simple version - render at calculated position)
        title_rect = title.get_rect(center=(self.config.SCREEN_WIDTH // 2, 120))
        
        # Shadow
        shadow = self.title_font.render(title_text, True, (0, 0, 0))
        shadow_rect = shadow.get_rect(center=(self.config.SCREEN_WIDTH // 2 + 4, 124))
        self.screen.blit(shadow, shadow_rect)
        
        # Main title
        self.screen.blit(title, title_rect)
        
        # Subtitle
        subtitle = self.subtitle_font.render(self.lang.get('subtitle'), True, self.config.LIGHT_BLUE)
        subtitle_rect = subtitle.get_rect(center=(self.config.SCREEN_WIDTH // 2, 200))
        self.screen.blit(subtitle, subtitle_rect)
    
    def _draw_demo_word(self):
        """Draw animated demo word"""
        # Label
        label = self.small_font.render(
            self.lang.get('tts_spell_word') if self.lang.is_italian() else 'Spell the word:',
            True, 
            self.config.WHITE
        )
        label_rect = label.get_rect(center=(self.config.SCREEN_WIDTH // 2, 320))
        self.screen.blit(label, label_rect)
        
        # Animated letters
        for i, letter_data in enumerate(self.demo_letters):
            # Rainbow color effect
            hue = (letter_data['color_hue'] + self.color_offset) % 360
            color = self._hsv_to_rgb(hue, 0.8, 1.0)
            
            # Draw letter with glow
            letter = self.letter_font.render(letter_data['char'], True, color)
            letter_rect = letter.get_rect(center=(int(letter_data['x']), int(letter_data['y'])))
            
            # Glow effect
            for offset in range(3, 0, -1):
                glow_alpha = 50
                glow_surface = pygame.Surface(letter.get_size(), pygame.SRCALPHA)
                glow_letter = self.letter_font.render(letter_data['char'], True, (*color, glow_alpha))
                glow_surface.blit(glow_letter, (0, 0))
                self.screen.blit(glow_surface, 
                               (letter_rect.x - offset, letter_rect.y - offset))
            
            # Main letter
            self.screen.blit(letter, letter_rect)
    
    def _draw_features(self):
        """Draw feature showcase"""
        if not self.features:
            return
        
        feature = self.features[self.current_feature]
        
        # Fade in/out effect
        fade_duration = 20
        if self.feature_timer < fade_duration:
            alpha = int(255 * (self.feature_timer / fade_duration))
        elif self.feature_timer > self.feature_display_time - fade_duration:
            alpha = int(255 * ((self.feature_display_time - self.feature_timer) / fade_duration))
        else:
            alpha = 255
        
        # Background box
        box_width = 700
        box_height = 150
        box_x = self.config.SCREEN_WIDTH // 2 - box_width // 2
        box_y = 520
        
        box_surface = pygame.Surface((box_width, box_height), pygame.SRCALPHA)
        pygame.draw.rect(box_surface, (0, 0, 0, min(180, alpha)), 
                        (0, 0, box_width, box_height), border_radius=15)
        pygame.draw.rect(box_surface, (*feature['color'], min(255, alpha)), 
                        (0, 0, box_width, box_height), 3, border_radius=15)
        self.screen.blit(box_surface, (box_x, box_y))
        
        # Feature title
        title = self.feature_font.render(feature['title'], True, feature['color'])
        title.set_alpha(alpha)
        title_rect = title.get_rect(center=(self.config.SCREEN_WIDTH // 2, box_y + 50))
        self.screen.blit(title, title_rect)
        
        # Feature subtitle
        subtitle = self.small_font.render(feature['subtitle'], True, self.config.WHITE)
        subtitle.set_alpha(alpha)
        subtitle_rect = subtitle.get_rect(center=(self.config.SCREEN_WIDTH // 2, box_y + 100))
        self.screen.blit(subtitle, subtitle_rect)
    
    def _draw_prompt(self):
        """Draw press any key prompt"""
        # Blinking effect
        if (self.timer // 30) % 2 == 0:
            text = self.lang.get('press_any_key') if self.lang.is_italian() else 'PRESS ANY KEY TO START'
            prompt = self.small_font.render(text, True, self.config.YELLOW)
            prompt_rect = prompt.get_rect(center=(self.config.SCREEN_WIDTH // 2, 
                                                   self.config.SCREEN_HEIGHT - 50))
            self.screen.blit(prompt, prompt_rect)
    
    def _hsv_to_rgb(self, h, s, v):
        """Convert HSV to RGB color"""
        h = h / 60.0
        i = int(h)
        f = h - i
        
        p = v * (1 - s)
        q = v * (1 - s * f)
        t = v * (1 - s * (1 - f))
        
        if i == 0:
            r, g, b = v, t, p
        elif i == 1:
            r, g, b = q, v, p
        elif i == 2:
            r, g, b = p, v, t
        elif i == 3:
            r, g, b = p, q, v
        elif i == 4:
            r, g, b = t, p, v
        else:
            r, g, b = v, p, q
        
        return (int(r * 255), int(g * 255), int(b * 255))

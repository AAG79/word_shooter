"""
Letter Entity - Moving letters with unpredictable trajectories
"""

import pygame
import random
import math

class Letter:
    """A floating letter with dynamic, unpredictable movement"""
    
    def __init__(self, char, config, x=None, y=None):
        self.char = char.upper()
        self.config = config
        
        # Position
        if x is None:
            self.x = random.randint(100, config.SCREEN_WIDTH - 100)
        else:
            self.x = x
        
        if y is None:
            self.y = random.randint(100, config.SCREEN_HEIGHT - 100)
        else:
            self.y = y
        
        # Movement - Enhanced with more variety
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(config.LETTER_SPEED_MIN, config.LETTER_SPEED_MAX)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        
        # Unpredictable movement patterns
        self.movement_pattern = random.choice(['sine_wave', 'spiral', 'zigzag', 'wobble', 'straight'])
        self.pattern_timer = 0
        self.pattern_amplitude = random.uniform(0.3, 0.8)
        self.pattern_frequency = random.uniform(0.02, 0.08)
        
        # Acceleration and deceleration
        self.acceleration = random.uniform(-0.02, 0.02)
        self.max_speed = random.uniform(1.5, 3.0)
        self.min_speed = random.uniform(0.3, 0.7)
        
        # Rotation for added unpredictability
        self.rotation_speed = random.uniform(-0.15, 0.15)
        self.direction_angle = angle
        
        # Random direction changes
        self.change_direction_timer = random.randint(120, 300)  # 2-5 seconds
        self.direction_change_chance = 0.3
        
        # Appearance
        self.color = random.choice(config.LETTER_COLORS)
        self.radius = config.LETTER_SIZE // 2
        self.font = pygame.font.Font(None, config.LETTER_SIZE)
        
        # State
        self.alive = True
        self.hit_animation = 0
        
        # Slowdown assistance
        self.slowdown_factor = 1.0  # 1.0 = normal speed, 0.3 = 30% speed
        
        # Hitbox
        self.update_rect()
    
    def update_rect(self):
        """Update collision rectangle"""
        self.rect = pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2
        )
    
    def apply_movement_pattern(self):
        """Apply unpredictable movement pattern"""
        self.pattern_timer += 1
        
        if self.movement_pattern == 'sine_wave':
            # Sine wave perpendicular to direction
            offset_angle = self.direction_angle + math.pi / 2
            wave = math.sin(self.pattern_timer * self.pattern_frequency) * self.pattern_amplitude
            self.vx += math.cos(offset_angle) * wave * 0.1
            self.vy += math.sin(offset_angle) * wave * 0.1
            
        elif self.movement_pattern == 'spiral':
            # Spiral motion
            self.direction_angle += self.pattern_frequency * 2
            speed = math.sqrt(self.vx**2 + self.vy**2)
            self.vx = math.cos(self.direction_angle) * speed
            self.vy = math.sin(self.direction_angle) * speed
            
        elif self.movement_pattern == 'zigzag':
            # Zigzag pattern
            if self.pattern_timer % 60 == 0:  # Change direction every second
                self.direction_angle += random.choice([-math.pi/4, math.pi/4])
                speed = math.sqrt(self.vx**2 + self.vy**2)
                self.vx = math.cos(self.direction_angle) * speed
                self.vy = math.sin(self.direction_angle) * speed
                
        elif self.movement_pattern == 'wobble':
            # Random wobble
            wobble_x = random.uniform(-0.2, 0.2)
            wobble_y = random.uniform(-0.2, 0.2)
            self.vx += wobble_x
            self.vy += wobble_y
    
    def apply_acceleration(self):
        """Apply acceleration/deceleration"""
        # Calculate current speed
        current_speed = math.sqrt(self.vx**2 + self.vy**2)
        
        # Apply acceleration
        if current_speed > 0:
            new_speed = current_speed + self.acceleration
            
            # Clamp speed
            new_speed = max(self.min_speed, min(self.max_speed, new_speed))
            
            # Update velocities maintaining direction
            scale = new_speed / current_speed
            self.vx *= scale
            self.vy *= scale
    
    def apply_slowdown(self, factor):
        """Apply slowdown factor to help struggling players"""
        self.slowdown_factor = factor
    
    def random_direction_change(self):
        """Randomly change direction"""
        self.change_direction_timer -= 1
        
        if self.change_direction_timer <= 0:
            if random.random() < self.direction_change_chance:
                # Change direction randomly
                angle_change = random.uniform(-math.pi/3, math.pi/3)
                self.direction_angle += angle_change
                
                speed = math.sqrt(self.vx**2 + self.vy**2)
                self.vx = math.cos(self.direction_angle) * speed
                self.vy = math.sin(self.direction_angle) * speed
                
                # Occasionally change pattern
                if random.random() < 0.3:
                    self.movement_pattern = random.choice(['sine_wave', 'spiral', 'zigzag', 'wobble', 'straight'])
            
            # Reset timer
            self.change_direction_timer = random.randint(120, 300)
    
    def update(self):
        """Update letter position with enhanced physics"""
        if not self.alive:
            self.hit_animation += 1
            return
        
        # Apply movement patterns
        self.apply_movement_pattern()
        
        # Apply acceleration/deceleration
        self.apply_acceleration()
        
        # Random direction changes
        self.random_direction_change()
        
        # Move (with slowdown factor applied)
        self.x += self.vx * self.slowdown_factor
        self.y += self.vy * self.slowdown_factor
        
        # Bounce off walls with variation
        if self.x - self.radius < 0:
            self.x = self.radius
            self.vx = abs(self.vx) * random.uniform(0.8, 1.0)  # Variable bounce
            self.direction_angle = math.atan2(self.vy, self.vx)
            # Chance to change pattern on bounce
            if random.random() < 0.2:
                self.movement_pattern = random.choice(['sine_wave', 'spiral', 'zigzag', 'wobble', 'straight'])
        elif self.x + self.radius > self.config.SCREEN_WIDTH:
            self.x = self.config.SCREEN_WIDTH - self.radius
            self.vx = -abs(self.vx) * random.uniform(0.8, 1.0)
            self.direction_angle = math.atan2(self.vy, self.vx)
            if random.random() < 0.2:
                self.movement_pattern = random.choice(['sine_wave', 'spiral', 'zigzag', 'wobble', 'straight'])
        
        if self.y - self.radius < 0:
            self.y = self.radius
            self.vy = abs(self.vy) * random.uniform(0.8, 1.0)
            self.direction_angle = math.atan2(self.vy, self.vx)
            if random.random() < 0.2:
                self.movement_pattern = random.choice(['sine_wave', 'spiral', 'zigzag', 'wobble', 'straight'])
        elif self.y + self.radius > self.config.SCREEN_HEIGHT:
            self.y = self.config.SCREEN_HEIGHT - self.radius
            self.vy = -abs(self.vy) * random.uniform(0.8, 1.0)
            self.direction_angle = math.atan2(self.vy, self.vx)
            if random.random() < 0.2:
                self.movement_pattern = random.choice(['sine_wave', 'spiral', 'zigzag', 'wobble', 'straight'])
        
        self.update_rect()
    
    def contains_point(self, x, y):
        """Check if point is inside letter"""
        distance = math.sqrt((x - self.x) ** 2 + (y - self.y) ** 2)
        return distance <= self.radius
    
    def hit(self):
        """Mark letter as hit"""
        self.alive = False
        self.hit_animation = 0
    
    def draw(self, screen):
        """Draw the letter"""
        if not self.alive:
            # Hit animation
            if self.hit_animation < 15:
                alpha = 255 - (self.hit_animation * 17)
                scale = 1 + (self.hit_animation * 0.1)
                
                # Create surface for fading effect
                temp_surf = pygame.Surface((self.radius * 4, self.radius * 4), pygame.SRCALPHA)
                
                # Draw expanding circle
                pygame.draw.circle(temp_surf, (*self.color, alpha),
                                 (self.radius * 2, self.radius * 2),
                                 int(self.radius * scale), 3)
                
                screen.blit(temp_surf, 
                          (self.x - self.radius * 2, self.y - self.radius * 2))
            return
        
        # Draw circle background
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(screen, self.config.WHITE, (int(self.x), int(self.y)), self.radius, 3)
        
        # Draw letter
        text = self.font.render(self.char, True, self.config.WHITE)
        text_rect = text.get_rect(center=(int(self.x), int(self.y)))
        screen.blit(text, text_rect)
    
    def is_animation_done(self):
        """Check if hit animation is done"""
        return not self.alive and self.hit_animation >= 15


class LetterManager:
    """Manages all floating letters"""
    
    def __init__(self, config):
        self.config = config
        self.letters = []
        self.word = ""
    
    def set_word(self, word):
        """Set target word and create letters"""
        self.word = word.upper()
        self.letters.clear()
        
        # Count how many of each letter we need
        letter_counts = {}
        for char in self.word:
            letter_counts[char] = letter_counts.get(char, 0) + 1
        
        # Create ALL required letters (with duplicates if needed)
        word_letters = []
        for char, count in letter_counts.items():
            for _ in range(count):
                word_letters.append(char)
        
        # Add random distractor letters to make it challenging
        # First, ensure we reach minimum letters
        extra_count = max(0, self.config.MIN_LETTERS - len(word_letters))
        alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        for _ in range(extra_count):
            # Don't add letters that are in the word to avoid confusion
            available = [c for c in alphabet if c not in letter_counts]
            if available:
                word_letters.append(random.choice(available))
        
        # Then add MANY MORE random distractor letters (100% more than current count)
        # This makes the game much more challenging
        additional_random = len(word_letters)  # Double the current count!
        for _ in range(additional_random):
            available = [c for c in alphabet if c not in letter_counts]
            if available:
                word_letters.append(random.choice(available))
        
        # Shuffle and create letters
        random.shuffle(word_letters)
        
        for char in word_letters:
            self.letters.append(Letter(char, self.config))
    
    def update(self):
        """Update all letters"""
        for letter in self.letters:
            letter.update()
        
        # Remove finished animations
        self.letters = [l for l in self.letters if l.alive or not l.is_animation_done()]
    
    def draw(self, screen):
        """Draw all letters"""
        for letter in self.letters:
            letter.draw(screen)
    
    def get_letter_at(self, x, y):
        """Get letter at position (if any)"""
        for letter in self.letters:
            if letter.alive and letter.contains_point(x, y):
                return letter
        return None
    
    def remove_letter(self, letter):
        """Remove a letter"""
        letter.hit()
    
    def count_available(self, char):
        """Count how many of a character are still available"""
        return sum(1 for letter in self.letters 
                  if letter.alive and letter.char == char)
    
    def apply_slowdown(self, factor):
        """Apply slowdown to all letters to help struggling players"""
        for letter in self.letters:
            if letter.alive:
                letter.apply_slowdown(factor)
    
    def check_and_respawn_missing_letters(self, current_position):
        """Check if required letters are still available and respawn if needed"""
        # Get remaining letters needed to complete the word
        remaining_word = self.word[current_position:]
        
        # Count what we need
        needed_counts = {}
        for char in remaining_word:
            needed_counts[char] = needed_counts.get(char, 0) + 1
        
        # Check what's available
        respawned = []
        for char, needed in needed_counts.items():
            available = self.count_available(char)
            missing = needed - available
            
            # Respawn missing letters
            if missing > 0:
                for _ in range(missing):
                    # Create new letter at random position
                    new_letter = Letter(char, self.config)
                    self.letters.append(new_letter)
                    respawned.append(char)
        
        return respawned

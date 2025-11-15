"""
Crosshair - Player aiming cursor
"""

import pygame
import math

class Crosshair:
    """Player's aiming crosshair"""
    
    def __init__(self, config, input_manager):
        self.config = config
        self.input_manager = input_manager
        self.x = config.SCREEN_WIDTH // 2
        self.y = config.SCREEN_HEIGHT // 2
        self.size = config.CROSSHAIR_SIZE
        self.shoot_cooldown = 0
        
        # Animation
        self.pulse = 0
    
    def update(self):
        """Update crosshair position"""
        # Get position from input manager (handles both mouse and joypad)
        self.x, self.y = self.input_manager.get_cursor_pos()
        
        # Update cooldown
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
        
        # Update pulse animation
        self.pulse = (self.pulse + 1) % 60
    
    def can_shoot(self):
        """Check if can shoot"""
        return self.shoot_cooldown == 0
    
    def shoot(self):
        """Fire the crosshair"""
        if self.can_shoot():
            self.shoot_cooldown = self.config.SHOOT_COOLDOWN
            return True
        return False
    
    def draw(self, screen):
        """Draw the crosshair"""
        # Pulse size
        pulse_offset = math.sin(self.pulse / 10) * 3
        size = self.size + pulse_offset
        
        # Determine color based on cooldown
        if self.shoot_cooldown > 0:
            color = self.config.RED
        else:
            color = self.config.GREEN
        
        # Draw crosshair lines
        line_length = size // 2
        thickness = 3
        
        # Horizontal line
        pygame.draw.line(screen, color,
                        (self.x - line_length, self.y),
                        (self.x + line_length, self.y),
                        thickness)
        
        # Vertical line
        pygame.draw.line(screen, color,
                        (self.x, self.y - line_length),
                        (self.x, self.y + line_length),
                        thickness)
        
        # Center circle
        pygame.draw.circle(screen, color, (self.x, self.y), 3)
        
        # Outer circle
        pygame.draw.circle(screen, color, (self.x, self.y), int(size // 2), 2)

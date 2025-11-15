"""
Background Generator - Creates procedural landscape backgrounds
"""

import pygame
import random
import math

class BackgroundGenerator:
    """Generates random landscape backgrounds for gameplay"""
    
    # Landscape themes with color palettes
    THEMES = {
        'sunset': {
            'sky_top': (255, 140, 60),
            'sky_bottom': (255, 200, 100),
            'mountain_1': (80, 40, 100),
            'mountain_2': (120, 60, 140),
            'ground': (60, 80, 40),
            'stars': False
        },
        'ocean': {
            'sky_top': (100, 180, 255),
            'sky_bottom': (150, 220, 255),
            'mountain_1': (40, 120, 180),
            'mountain_2': (60, 150, 200),
            'ground': (200, 180, 120),
            'stars': False
        },
        'night': {
            'sky_top': (10, 10, 40),
            'sky_bottom': (30, 30, 80),
            'mountain_1': (20, 20, 50),
            'mountain_2': (40, 40, 70),
            'ground': (20, 30, 20),
            'stars': True
        },
        'forest': {
            'sky_top': (120, 180, 220),
            'sky_bottom': (180, 220, 240),
            'mountain_1': (40, 100, 60),
            'mountain_2': (60, 140, 80),
            'ground': (80, 120, 60),
            'stars': False
        },
        'desert': {
            'sky_top': (255, 200, 120),
            'sky_bottom': (255, 230, 160),
            'mountain_1': (180, 140, 100),
            'mountain_2': (220, 180, 140),
            'ground': (200, 160, 100),
            'stars': False
        },
        'winter': {
            'sky_top': (200, 220, 240),
            'sky_bottom': (230, 240, 250),
            'mountain_1': (180, 200, 220),
            'mountain_2': (220, 230, 240),
            'ground': (240, 245, 250),
            'stars': False
        },
        'dawn': {
            'sky_top': (255, 180, 200),
            'sky_bottom': (255, 220, 180),
            'mountain_1': (100, 60, 120),
            'mountain_2': (140, 80, 160),
            'ground': (80, 100, 80),
            'stars': False
        },
        'twilight': {
            'sky_top': (60, 40, 100),
            'sky_bottom': (140, 80, 160),
            'mountain_1': (40, 30, 80),
            'mountain_2': (80, 50, 120),
            'ground': (40, 60, 40),
            'stars': True
        }
    }
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.current_theme = None
        self.current_background = None
    
    def generate_random_background(self):
        """Generate a new random landscape background"""
        # Choose random theme
        theme_name = random.choice(list(self.THEMES.keys()))
        self.current_theme = theme_name
        theme = self.THEMES[theme_name]
        
        # Create surface
        background = pygame.Surface((self.width, self.height))
        
        # Draw gradient sky
        self._draw_gradient_sky(background, theme['sky_top'], theme['sky_bottom'])
        
        # Add stars if night theme
        if theme['stars']:
            self._draw_stars(background)
        
        # Draw distant mountains (3 layers for depth)
        self._draw_mountain_range(background, theme['mountain_2'], 0.3, self.height * 0.4)
        self._draw_mountain_range(background, theme['mountain_1'], 0.5, self.height * 0.5)
        
        # Draw ground/horizon
        self._draw_ground(background, theme['ground'])
        
        # Add semi-transparent overlay for better letter visibility
        overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 100))  # Darken background slightly
        background.blit(overlay, (0, 0))
        
        self.current_background = background
        return background
    
    def _draw_gradient_sky(self, surface, top_color, bottom_color):
        """Draw a gradient sky from top to bottom"""
        for y in range(self.height):
            # Calculate interpolation factor
            factor = y / self.height
            
            # Interpolate between top and bottom colors
            r = int(top_color[0] + (bottom_color[0] - top_color[0]) * factor)
            g = int(top_color[1] + (bottom_color[1] - top_color[1]) * factor)
            b = int(top_color[2] + (bottom_color[2] - top_color[2]) * factor)
            
            pygame.draw.line(surface, (r, g, b), (0, y), (self.width, y))
    
    def _draw_stars(self, surface):
        """Draw random stars for night sky"""
        num_stars = random.randint(50, 100)
        for _ in range(num_stars):
            x = random.randint(0, self.width)
            y = random.randint(0, self.height // 2)
            brightness = random.randint(150, 255)
            size = random.choice([1, 1, 1, 2])  # Mostly small stars
            
            pygame.draw.circle(surface, (brightness, brightness, brightness), (x, y), size)
    
    def _draw_mountain_range(self, surface, color, opacity, base_height):
        """Draw a mountain range with random peaks"""
        # Create semi-transparent surface for this mountain layer
        mountain_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        
        # Adjust color with opacity
        mountain_color = (*color, int(255 * opacity))
        
        # Generate random mountain peaks
        num_peaks = random.randint(3, 6)
        points = [(0, self.height)]  # Start at bottom left
        
        for i in range(num_peaks + 1):
            x = int((i / num_peaks) * self.width)
            # Random peak height
            peak_variance = random.randint(-50, 100)
            y = int(base_height + peak_variance)
            points.append((x, y))
        
        points.append((self.width, self.height))  # End at bottom right
        
        # Draw mountain polygon
        if len(points) >= 3:
            pygame.draw.polygon(mountain_surface, mountain_color, points)
        
        surface.blit(mountain_surface, (0, 0))
    
    def _draw_ground(self, surface, color):
        """Draw ground/horizon"""
        ground_height = self.height // 4
        ground_y = self.height - ground_height
        
        # Draw ground rectangle
        pygame.draw.rect(surface, color, (0, ground_y, self.width, ground_height))
        
        # Add subtle texture with random dots
        for _ in range(50):
            x = random.randint(0, self.width)
            y = random.randint(ground_y, self.height)
            shade = random.randint(-20, 20)
            dot_color = (
                max(0, min(255, color[0] + shade)),
                max(0, min(255, color[1] + shade)),
                max(0, min(255, color[2] + shade))
            )
            pygame.draw.circle(surface, dot_color, (x, y), random.randint(1, 3))
    
    def get_current_background(self):
        """Get the current background surface"""
        if self.current_background is None:
            self.generate_random_background()
        return self.current_background
    
    def get_theme_name(self):
        """Get the current theme name"""
        return self.current_theme if self.current_theme else "none"

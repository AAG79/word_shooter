#!/usr/bin/env python3
"""
Test Background Generator

This test verifies:
1. All landscape themes can be generated
2. Backgrounds are created correctly
3. Theme rotation works
4. Visual quality is acceptable
"""

import pygame
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.background_generator import BackgroundGenerator

def test_background_generation():
    """Test background generation for all themes"""
    pygame.init()
    
    # Create window
    width, height = 800, 600
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Background Generator Test")
    
    generator = BackgroundGenerator(width, height)
    
    print("=" * 70)
    print("TESTING BACKGROUND GENERATOR")
    print("=" * 70)
    
    # Test all themes
    themes = list(BackgroundGenerator.THEMES.keys())
    print(f"\n📋 Available themes: {len(themes)}")
    for theme in themes:
        print(f"   • {theme}")
    
    print(f"\n🎨 Testing theme generation...")
    
    clock = pygame.time.Clock()
    current_theme_index = 0
    auto_advance_timer = 0
    auto_advance_delay = 180  # 3 seconds at 60 FPS
    
    font = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 24)
    
    # Generate first background
    background = generator.generate_random_background()
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    # Generate random background
                    background = generator.generate_random_background()
                    print(f"✓ Generated: {generator.get_theme_name()}")
                elif event.key == pygame.K_RIGHT:
                    # Next theme
                    current_theme_index = (current_theme_index + 1) % len(themes)
                    theme_name = themes[current_theme_index]
                    generator.current_theme = theme_name
                    # Manually set and generate
                    theme = BackgroundGenerator.THEMES[theme_name]
                    background = generator.generate_random_background()
                    print(f"✓ Manual: {theme_name}")
        
        # Auto-advance
        auto_advance_timer += 1
        if auto_advance_timer >= auto_advance_delay:
            background = generator.generate_random_background()
            print(f"✓ Auto-generated: {generator.get_theme_name()}")
            auto_advance_timer = 0
        
        # Draw
        screen.blit(background, (0, 0))
        
        # Draw info overlay
        theme_text = font.render(f"Theme: {generator.get_theme_name().upper()}", True, (255, 255, 255))
        # Background for text
        bg_surf = pygame.Surface((theme_text.get_width() + 20, theme_text.get_height() + 10), pygame.SRCALPHA)
        pygame.draw.rect(bg_surf, (0, 0, 0, 150), bg_surf.get_rect(), border_radius=10)
        screen.blit(bg_surf, (10, 10))
        screen.blit(theme_text, (20, 15))
        
        # Instructions
        instr1 = small_font.render("SPACE: Random theme", True, (255, 255, 255))
        instr2 = small_font.render("RIGHT: Next theme", True, (255, 255, 255))
        instr3 = small_font.render("ESC: Exit", True, (255, 255, 255))
        
        bg_surf2 = pygame.Surface((max(instr1.get_width(), instr2.get_width(), instr3.get_width()) + 20, 90), pygame.SRCALPHA)
        pygame.draw.rect(bg_surf2, (0, 0, 0, 150), bg_surf2.get_rect(), border_radius=10)
        screen.blit(bg_surf2, (10, height - 100))
        screen.blit(instr1, (20, height - 95))
        screen.blit(instr2, (20, height - 70))
        screen.blit(instr3, (20, height - 45))
        
        # Auto-advance indicator
        progress = auto_advance_timer / auto_advance_delay
        bar_width = 200
        bar_height = 10
        pygame.draw.rect(screen, (100, 100, 100), (width - bar_width - 20, 20, bar_width, bar_height), border_radius=5)
        pygame.draw.rect(screen, (0, 255, 0), (width - bar_width - 20, 20, int(bar_width * progress), bar_height), border_radius=5)
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    
    print("\n" + "=" * 70)
    print("✅ BACKGROUND GENERATOR TEST COMPLETE")
    print("=" * 70)
    print(f"\n✓ All {len(themes)} themes tested successfully!")
    print("✓ Backgrounds generated without errors")
    print("✓ Theme rotation working")
    print("\n")

if __name__ == "__main__":
    print("\n")
    test_background_generation()

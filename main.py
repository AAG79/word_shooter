#!/usr/bin/env python3
"""
Word Shooter - Educational Word Building Game
Shoot letters in the correct order to spell words!
"""

import pygame
import sys
from game.game_manager import GameManager
from utils.config import Config
from utils.sound_manager import SoundManager
from utils.tts_manager import TTSManager
from utils.input_manager import InputManager
from utils.language_manager import LanguageManager

def main():
    """Initialize and run the game"""
    # Initialize Pygame
    pygame.init()
    pygame.mixer.init()
    
    # Load configuration
    config = Config()
    
    # Initialize managers
    sound_manager = SoundManager(config)
    tts_manager = TTSManager()
    input_manager = InputManager()
    language_manager = LanguageManager()
    
    # Create game window
    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    pygame.display.set_caption("Word Shooter - Learn to Spell!")
    
    # Create game manager
    game_manager = GameManager(screen, config, sound_manager, tts_manager, input_manager, language_manager)
    
    # Main game loop
    clock = pygame.time.Clock()
    running = True
    
    while running:
        # Handle events
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False
        
        # Update game state
        game_manager.update(events)
        
        # Draw everything
        game_manager.draw()
        
        # Update display
        pygame.display.flip()
        
        # Maintain frame rate
        clock.tick(config.FPS)
    
    # Cleanup
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

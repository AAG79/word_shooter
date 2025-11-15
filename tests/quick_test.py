"""
Quick test to verify game can start
"""

import pygame
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.config import Config
from utils.sound_manager import SoundManager
from utils.tts_manager import TTSManager
from utils.input_manager import InputManager
from utils.language_manager import LanguageManager
from game.game_manager import GameManager

def test_game_initialization():
    """Test that game can initialize"""
    pygame.init()
    
    config = Config()
    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    sound_manager = SoundManager(config)
    tts_manager = TTSManager()
    input_manager = InputManager()
    language_manager = LanguageManager()
    
    game_manager = GameManager(screen, config, sound_manager, tts_manager, input_manager, language_manager)
    
    assert game_manager is not None
    assert game_manager.state is not None
    assert game_manager.score == 0
    assert game_manager.lives == config.LIVES
    
    pygame.quit()
    print("✓ Game initialization test passed")

def test_configuration():
    """Test configuration"""
    config = Config()
    
    assert config.SCREEN_WIDTH > 0
    assert config.SCREEN_HEIGHT > 0
    assert config.FPS > 0
    assert len(config.WORD_LISTS['easy']) > 0
    assert len(config.WORD_LISTS['medium']) > 0
    assert len(config.WORD_LISTS['hard']) > 0
    
    print("✓ Configuration test passed")

def test_sound_manager():
    """Test sound manager"""
    pygame.init()
    
    config = Config()
    sound_manager = SoundManager(config)
    
    # Test sound methods don't crash
    sound_manager.play_shoot()
    sound_manager.play_correct()
    sound_manager.play_wrong()
    sound_manager.stop_all()
    
    pygame.quit()
    print("✓ Sound manager test passed")

if __name__ == "__main__":
    print("Running quick tests...")
    print()
    
    test_configuration()
    test_game_initialization()
    test_sound_manager()
    
    print()
    print("All quick tests passed! ✓")

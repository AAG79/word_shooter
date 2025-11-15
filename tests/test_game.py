"""
Comprehensive game tests
"""

import pytest
import pygame
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.config import Config
from utils.sound_manager import SoundManager
from utils.tts_manager import TTSManager
from utils.input_manager import InputManager
from utils.language_manager import LanguageManager
from game.game_manager import GameManager
from game.entities.letter import Letter, LetterManager
from game.entities.crosshair import Crosshair

@pytest.fixture
def pygame_init():
    """Initialize pygame for tests"""
    pygame.init()
    yield
    pygame.quit()

@pytest.fixture
def config():
    """Create config instance"""
    return Config()

@pytest.fixture
def input_manager(pygame_init):
    """Create input manager instance"""
    return InputManager()

@pytest.fixture
def language_manager():
    """Create language manager instance"""
    return LanguageManager()

@pytest.fixture
def game_setup(pygame_init, config, input_manager, language_manager):
    """Setup game for testing"""
    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    sound_manager = SoundManager(config)
    tts_manager = TTSManager()
    game_manager = GameManager(screen, config, sound_manager, tts_manager, input_manager, language_manager)
    return game_manager, config

def test_config_values(config):
    """Test configuration values"""
    assert config.SCREEN_WIDTH == 1000
    assert config.SCREEN_HEIGHT == 700
    assert config.FPS == 60
    assert config.LIVES == 3
    assert config.POINTS_CORRECT == 100
    assert config.POINTS_WRONG == -50
    assert config.TIME_PENALTY_THRESHOLD == 3600  # 1 minute in frames

def test_word_lists(config):
    """Test word lists are valid"""
    # Test English word lists
    for difficulty in ['easy', 'medium', 'hard']:
        assert difficulty in config.WORD_LISTS
        words = config.WORD_LISTS[difficulty]
        assert len(words) > 0
        for word in words:
            assert word.isupper()
            assert word.isalpha()
    
    # Test Italian word lists
    for difficulty in ['easy', 'medium', 'hard']:
        assert difficulty in config.WORD_LISTS_ITALIAN
        words = config.WORD_LISTS_ITALIAN[difficulty]
        assert len(words) > 0
        for word in words:
            assert word.isupper()
            assert word.isalpha()
    
    # Test letter reminder interval
    assert config.LETTER_REMINDER_INTERVAL == 600  # 10 seconds

def test_game_manager_init(game_setup):
    """Test game manager initialization"""
    game_manager, config = game_setup
    
    assert game_manager.score == 0
    assert game_manager.lives == config.LIVES
    assert game_manager.level == 1
    assert game_manager.state is not None

def test_letter_creation(pygame_init, config):
    """Test letter entity creation"""
    letter = Letter('A', config, 100, 100)
    
    assert letter.char == 'A'
    assert letter.x == 100
    assert letter.y == 100
    assert letter.alive == True
    assert letter.radius == config.LETTER_SIZE // 2

def test_letter_collision(pygame_init, config):
    """Test letter collision detection"""
    letter = Letter('B', config, 200, 200)
    
    # Point inside
    assert letter.contains_point(200, 200) == True
    
    # Point outside
    assert letter.contains_point(500, 500) == False

def test_letter_manager(pygame_init, config):
    """Test letter manager"""
    manager = LetterManager(config)
    manager.set_word('CAT')
    
    # Should create letters
    assert len(manager.letters) >= 3
    
    # Should contain required letters
    assert manager.count_available('C') >= 1
    assert manager.count_available('A') >= 1
    assert manager.count_available('T') >= 1

def test_crosshair(pygame_init, config, input_manager):
    """Test crosshair"""
    crosshair = Crosshair(config, input_manager)
    
    assert crosshair.can_shoot() == True
    
    # After shooting, should have cooldown
    crosshair.shoot()
    assert crosshair.can_shoot() == False
    assert crosshair.shoot_cooldown > 0

def test_score_system(game_setup):
    """Test scoring system"""
    game_manager, config = game_setup
    
    initial_score = game_manager.score
    
    # Add points
    game_manager.add_score(100)
    assert game_manager.score == initial_score + 100
    
    # Negative points
    game_manager.add_score(-50)
    assert game_manager.score == initial_score + 50
    
    # Can't go below 0
    game_manager.add_score(-1000)
    assert game_manager.score == 0

def test_lives_system(game_setup):
    """Test lives system"""
    game_manager, config = game_setup
    
    initial_lives = game_manager.lives
    
    # Lose a life
    game_manager.lose_life()
    assert game_manager.lives == initial_lives - 1

def test_level_progression(game_setup):
    """Test level progression"""
    game_manager, config = game_setup
    
    initial_level = game_manager.level
    
    # Complete words
    for _ in range(config.WORDS_PER_LEVEL):
        game_manager.word_completed()
    
    # Should level up
    assert game_manager.level == initial_level + 1

def test_difficulty_scaling(game_setup):
    """Test difficulty increases with level"""
    game_manager, config = game_setup
    
    # Start new game with easy difficulty
    game_manager.start_game('easy')
    assert game_manager.difficulty == 'easy'
    
    # Simulate advancing to level 3
    game_manager.level = 2
    game_manager.words_completed = config.WORDS_PER_LEVEL
    game_manager.level_up()
    assert game_manager.difficulty == 'medium'
    
    # Simulate advancing to level 5
    game_manager.level = 4
    game_manager.words_completed = config.WORDS_PER_LEVEL
    game_manager.level_up()
    assert game_manager.difficulty == 'hard'

def test_state_transitions(game_setup):
    """Test state transitions"""
    game_manager, config = game_setup
    
    # Start in menu
    assert game_manager.state.__class__.__name__ == 'MenuState'
    
    # Start game
    game_manager.start_game('easy')
    assert game_manager.state.__class__.__name__ == 'PlayState'
    
    # Game over
    game_manager.game_over()
    assert game_manager.state.__class__.__name__ == 'GameOverState'

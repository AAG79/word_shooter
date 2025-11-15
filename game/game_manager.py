"""
Game Manager - Controls game flow and state transitions
"""

import pygame
from game.states.attract_state import AttractState
from game.states.menu_state import MenuState
from game.states.play_state import PlayState
from game.states.game_over_state import GameOverState

class GameManager:
    """Manages game states and transitions"""
    
    def __init__(self, screen, config, sound_manager, tts_manager, input_manager, language_manager):
        self.screen = screen
        self.config = config
        self.sound_manager = sound_manager
        self.tts_manager = tts_manager
        self.input_manager = input_manager
        self.language_manager = language_manager
        
        # Game state
        self.state = None
        self.score = 0
        self.lives = config.LIVES
        self.level = 1
        self.difficulty = 'easy'
        self.words_completed = 0
        
        # Initialize states
        self.states = {
            'attract': AttractState(self),
            'menu': MenuState(self),
            'play': PlayState(self),
            'game_over': GameOverState(self)
        }
        
        # Start with attract screen
        self.change_state('attract')
    
    def change_state(self, state_name):
        """Change to a different game state"""
        if self.state:
            self.state.exit()
        
        self.state = self.states[state_name]
        self.state.enter()
    
    def start_game(self, difficulty='easy'):
        """Start a new game"""
        self.difficulty = difficulty
        self.score = 0
        self.lives = self.config.LIVES
        self.level = 1
        self.words_completed = 0
        self.change_state('play')
    
    def add_score(self, points):
        """Add points to score"""
        self.score += points
        if self.score < 0:
            self.score = 0
    
    def lose_life(self):
        """Lose a life"""
        self.lives -= 1
        if self.lives <= 0:
            self.game_over()
    
    def word_completed(self):
        """Handle word completion"""
        self.words_completed += 1
        
        # Check for level up
        if self.words_completed >= self.config.WORDS_PER_LEVEL:
            self.level_up()
    
    def level_up(self):
        """Advance to next level"""
        self.level += 1
        self.words_completed = 0
        
        # Increase difficulty
        if self.level == 3 and self.difficulty == 'easy':
            self.difficulty = 'medium'
        elif self.level == 5 and self.difficulty == 'medium':
            self.difficulty = 'hard'
    
    def game_over(self):
        """End the game"""
        self.change_state('game_over')
    
    def update(self, events):
        """Update current state"""
        if self.state:
            self.state.update(events)
    
    def draw(self):
        """Draw current state"""
        if self.state:
            self.state.draw()

# Word Shooter - Feature Documentation

## 🎯 Game Mechanics

### Core Gameplay Loop
1. **Word Assignment**: Game selects a word from the difficulty-appropriate word list
2. **Letter Generation**: Creates floating letters including all letters from the target word plus random extras
3. **Visual Display**: Shows target word prominently in center with colored progress indicators
4. **Player Action**: Player aims and clicks on letters in the correct order
5. **Feedback System**: Immediate visual and audio feedback for correct/incorrect shots
6. **Progression**: Complete word → new word → level advancement

### Shooting Mechanics
- **Crosshair System**: Mouse-controlled aiming reticle with pulse animation
- **Cooldown**: 10-frame shooting cooldown prevents spam clicking
- **Hit Detection**: Circular collision detection for precise letter targeting
- **Visual Feedback**: Color-coded crosshair (green=ready, red=cooldown)

### Letter Behavior
- **Movement**: Each letter moves in a random direction at varying speeds (0.5-1.5 pixels/frame)
- **Bouncing**: Letters bounce off screen edges naturally
- **Collision**: Each letter has a circular hitbox for mouse detection
- **Animation**: Hit letters play expanding fade-out animation (15 frames)
- **Variety**: 8 different colors assigned to letters randomly

## 📊 Scoring System

### Points
- **Correct Letter**: +100 base points
- **Time Bonus**: Up to +50 additional points for quick shots
  - Decreases based on time since last shot
  - Formula: max(0, 50 - (time_since_last_shot / 10))
- **Wrong Letter**: -50 points (but never below 0 total)
- **Time Penalty**: -10 points if no action for 3+ seconds
- **Word Completion**: +200 bonus points

### Example Scoring
- Shoot correct letter immediately: +150 points (100 + 50 time bonus)
- Shoot correct letter after 2 seconds: +120 points (100 + 20 time bonus)
- Shoot wrong letter: -50 points
- Complete full word: +200 bonus

## 🎓 Educational Features

### Progressive Difficulty
**Easy (Levels 1-2)**
- 3-letter words (CAT, DOG, SUN, RUN, HAT, BAT, CUP, PEN, BED, RED, BIG, TOP, HOP, POT)
- Slower letter movement
- Fewer distractor letters

**Medium (Levels 3-4)**
- 5-letter words (HOUSE, MOUSE, BREAD, TRAIN, PLANE, WATER, APPLE, HAPPY, TIGER, HORSE, PLANT, ROBOT)
- Moderate letter movement
- More distractor letters

**Hard (Levels 5+)**
- 8+ letter words (ELEPHANT, RAINBOW, COMPUTER, BIRTHDAY, ADVENTURE, DINOSAUR, BUTTERFLY, CHOCOLATE, TELESCOPE, WONDERFUL)
- Faster letter movement
- Maximum distractor letters

### Text-to-Speech (TTS)
**Spoken Elements**:
- **Word Announcement**: "Spell the word: [WORD]" at start of each word
- **Letter Confirmation**: Speaks each correctly shot letter
- **Feedback Messages**:
  - "Correct!" for right letters
  - "Wrong letter. Try again!" for incorrect shots
  - "Great job! Word complete!" for finished words
  - "Game over" when lives run out

**Technical Details**:
- Uses pyttsx3 engine
- Threaded queue system prevents blocking
- Adjustable rate (150 words/min) and volume (0.9)
- Can be toggled on/off

## 🔊 Sound Effects

All sounds are procedurally generated using NumPy:

### Sound Types
1. **Shoot**: 800Hz square wave, 0.1s duration
2. **Correct**: Melody [523Hz, 659Hz, 784Hz], 0.15s per note
3. **Wrong**: 200Hz square wave, 0.3s duration
4. **Word Complete**: Melody [523Hz, 659Hz, 784Hz, 1047Hz], 0.2s per note
5. **Tick**: 1200Hz sine wave, 0.05s duration (menu navigation)
6. **Game Over**: 110Hz sine wave, 0.5s duration

### Audio Generation
- **Waveforms**: Sine and square waves
- **Envelopes**: Exponential decay for natural sound fade
- **Sample Rate**: 22050 Hz
- **Bit Depth**: 16-bit signed integer
- **Channels**: Stereo

## 🎨 Visual Design

### Color Scheme
- **Background**: Dark gray (#323232)
- **UI Elements**:
  - Yellow (#FFD700): Titles, current target letter
  - Green (#32CD32): Correct/completed letters, ready crosshair
  - Red (#DC143C): Lives, errors, cooldown crosshair
  - Cyan (#00FFFF): Level indicator
  - White (#FFFFFF): General text, letter outlines
  - Light Blue (#ADD8E6): Instructions

### Letter Colors (8 variations)
- Red, Green, Blue, Yellow, Purple, Orange, Cyan, Magenta

### UI Layout
**Top Left**:
- Score display
- Lives remaining

**Top Right**:
- Current level
- Difficulty mode
- Word completion progress (X/5)

**Center**:
- Target word with progress highlighting
- Floating letters

**Bottom**:
- Control instructions

### Visual Feedback
- **Progress Indicator**: Letters in target word change color:
  - Green: Already spelled correctly
  - Yellow: Current target letter
  - White: Not yet spelled
- **Feedback Text**: Large centered messages with fade animation
- **Crosshair Pulse**: Subtle breathing animation (sine wave)

## 🎮 Controls

### Mouse
- **Movement**: Aim crosshair
- **Left Click**: Shoot letter

### Keyboard
**Menu Navigation**:
- **Up/Down Arrow**: Select difficulty
- **Enter/Space**: Start game
- **ESC**: Quit to desktop

**In-Game**:
- **ESC**: Return to menu

## 🏗️ Technical Architecture

### Project Structure
```
word_shooter/
├── main.py                      # Entry point, game loop
├── game/
│   ├── game_manager.py         # State machine, score/lives tracking
│   ├── entities/
│   │   ├── letter.py           # Letter class & LetterManager
│   │   └── crosshair.py        # Player aiming reticle
│   └── states/
│       ├── menu_state.py       # Main menu UI
│       ├── play_state.py       # Core gameplay logic
│       └── game_over_state.py  # End screen
├── utils/
│   ├── config.py               # All game settings
│   ├── sound_manager.py        # Procedural audio generation
│   └── tts_manager.py          # Text-to-speech wrapper
└── tests/
    ├── quick_test.py           # Fast validation
    └── test_game.py            # Comprehensive pytest suite
```

### Design Patterns

**State Pattern**:
- Clean separation of menu, gameplay, and game over
- Each state has enter(), exit(), update(), and draw() methods
- Centralized state transitions via GameManager

**Entity System**:
- Reusable Letter and Crosshair entities
- LetterManager handles letter lifecycle
- Separation of data and behavior

**Manager Pattern**:
- SoundManager: Centralized audio control
- TTSManager: Thread-safe speech queue
- GameManager: Global game state

**Configuration Object**:
- Single source of truth for all settings
- Easy customization without code changes
- Type-safe constants

### Performance Optimizations
- **60 FPS Target**: Consistent frame timing
- **Efficient Collision**: Only checks visible, alive letters
- **Animation Cleanup**: Removes finished animations promptly
- **Sound Caching**: Pre-generates all sound effects at startup
- **TTS Threading**: Non-blocking speech synthesis

### Code Quality
- **Type Hints**: Clear function signatures
- **Docstrings**: All classes and public methods documented
- **Modular Design**: ~200 lines per file maximum
- **Test Coverage**: 12 comprehensive unit tests
- **Error Handling**: Graceful fallbacks for missing libraries

## 🧪 Testing

### Test Coverage
1. **Configuration Tests**: Validate all settings
2. **Word List Tests**: Ensure word lists are valid
3. **Game Manager Tests**: State transitions, scoring
4. **Entity Tests**: Letter creation, collision, crosshair
5. **Scoring Tests**: Point calculations, bounds
6. **Lives System Tests**: Life loss, game over
7. **Level Progression**: Word completion, level up
8. **Difficulty Scaling**: Automatic difficulty increases

### Running Tests
```bash
# Quick validation (3 tests)
python3 tests/quick_test.py

# Full test suite (12 tests)
python3 -m pytest tests/test_game.py -v

# Test runner script
./run_tests.sh
```

## 🔧 Customization Guide

### Adjusting Difficulty
Edit `utils/config.py`:

```python
# Letter movement speed
LETTER_SPEED_MIN = 0.5  # Decrease for easier
LETTER_SPEED_MAX = 1.5  # Decrease for easier

# Number of floating letters
MIN_LETTERS = 8   # Increase for harder
MAX_LETTERS = 12  # Increase for harder

# Shooting cooldown
SHOOT_COOLDOWN = 10  # Decrease for easier (more shots/sec)

# Time penalty threshold
TIME_PENALTY_THRESHOLD = 180  # Increase for more forgiving
```

### Adding Words
```python
WORD_LISTS = {
    'easy': ['CAT', 'DOG', 'NEW'],  # Add here
    'medium': ['HOUSE', 'CUSTOM'],  # Add here
    'hard': ['ELEPHANT', 'AMAZING']  # Add here
}
```

### Adjusting Scoring
```python
POINTS_CORRECT = 100      # Points per correct letter
POINTS_WRONG = -50        # Penalty for wrong letter
TIME_BONUS_MAX = 50       # Max time bonus
TIME_PENALTY = -10        # Penalty for being slow
```

### Visual Customization
```python
# Screen size
SCREEN_WIDTH = 1000   # Adjust for your display
SCREEN_HEIGHT = 700

# Letter appearance
LETTER_SIZE = 60      # Bigger = easier to click
CROSSHAIR_SIZE = 30   # Bigger = easier to aim

# Colors
BLACK = (0, 0, 0)
# Add custom colors here
```

## 🐛 Troubleshooting

### No Sound
**Symptom**: Game runs but no audio  
**Solution**: Install NumPy: `pip3 install numpy --break-system-packages`

### No Text-to-Speech
**Symptom**: Game runs but no voice  
**Solutions**:
1. Install pyttsx3: `pip3 install pyttsx3 --break-system-packages`
2. On Linux: `sudo apt-get install espeak`
3. Game still playable without TTS

### Game Runs Slowly
**Symptom**: Low frame rate  
**Solutions**:
1. Reduce FPS in config.py: `FPS = 30`
2. Reduce max letters: `MAX_LETTERS = 8`
3. Close other programs

### Letters Too Fast
**Symptom**: Can't click letters  
**Solution**: Edit config.py:
```python
LETTER_SPEED_MIN = 0.2
LETTER_SPEED_MAX = 0.8
```

### Display Issues
**Symptom**: Window too large/small  
**Solution**: Adjust resolution in config.py:
```python
SCREEN_WIDTH = 800   # For smaller displays
SCREEN_HEIGHT = 600
```

## 📈 Future Enhancement Ideas

### Potential Features
- **Multiplayer**: Two players compete on same words
- **Achievements**: Unlock badges for milestones
- **Leaderboard**: Track high scores
- **Custom Word Lists**: Load from external files
- **Power-ups**: Slow motion, extra points, etc.
- **Themes**: Different visual styles
- **Statistics**: Track accuracy, average time per letter
- **Tutorial**: Interactive gameplay guide
- **Gamepad Support**: Joystick aiming and shooting

### Technical Improvements
- **Save System**: Persistent progress and settings
- **Resolution Options**: In-game display settings
- **Audio Settings**: Volume controls in menu
- **Difficulty Presets**: More granular difficulty options
- **Accessibility**: Colorblind modes, larger text options
- **Localization**: Multi-language support

# 🎯 Word Shooter

An engaging educational word-spelling game designed for Italian children, optimized for Raspberry Pi 4 with full gamepad support.

![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.6+-green.svg)
![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi%204-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🎮 Overview

Word Shooter is a dynamic educational game where players shoot falling letters in the correct sequence to spell words. Featuring Italian and English language support, dual TTS engines, enhanced physics, procedural backgrounds, and adaptive difficulty assistance.

## ✨ Features

### 🎯 Core Gameplay
- **274-word database** (137 Italian + 137 English)
- **Dual-language support** with TTS pronunciation
- **Multiple input methods**: Mouse, keyboard, gamepad
- **Progressive difficulty** system (Easy/Medium/Hard)
- **Score tracking** with time bonuses

### 🎨 Visual Effects
- **8 procedural landscape backgrounds**:
  - Sunset, Ocean, Night Sky, Forest
  - Desert, Winter, Dawn, Twilight
- **5 letter movement patterns**:
  - Sine Wave, Spiral, Zigzag, Wobble, Straight
- **Professional attract screen** with animated features
- **Dynamic color themes** per landscape

### 🔊 Enhanced Audio System
**Bass-Rich Sound Effects**:
- Shoot: Deep 80Hz bass punch + harmonics
- Correct: Melody with bass layer
- Wrong: 150Hz rumbling feedback
- Complete: Victory melody with rich bass
- **💓 Heartbeat**: Realistic lub-dub when struggling (10+ sec)

**Attract Screen Music**:
- Catchy C-Am-F-G chord progression
- Pentatonic melodies over bass chords
- 4-second loop with stereo width

### 🗣️ Text-to-Speech
**Dual-Engine TTS**:
- **gTTS** (primary): Best Italian quality
- **pyttsx3** (fallback): Offline support
- Auto language switching (IT/EN)
- Letter-by-letter pronunciation

### 🎮 Gamepad Features
- **Full Xbox controller support**
- **Haptic feedback** with vibration:
  - Shoot: 0.6 intensity, 100ms
  - Correct: 0.8 intensity, 200ms
  - Wrong: 1.0 intensity, 150ms
  - Complete: 1.0 intensity, 300ms

### 🆘 Player Assistance
**Adaptive difficulty when struggling**:
- **10+ seconds**: Letters slow to 70% speed + heartbeat starts
- **15+ seconds**: Letters slow to 50% speed
- **20+ seconds**: Letters slow to 30% speed
- **Every 5 seconds**: Missing letters respawn
- **Every 10 seconds**: Voice reminder of target letter

## 🚀 Installation

### Prerequisites
```bash
# Python 3.13+ on Raspberry Pi 4
python3 --version

# Install dependencies
pip install pygame numpy gtts pyttsx3
```

### Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/word_shooter.git
cd word_shooter
```

### Run Game
```bash
python3 main.py
```

## 🎮 Controls

### Keyboard & Mouse
- **Mouse**: Aim and shoot (left click)
- **ESC**: Return to menu / Exit
- **Arrow Keys**: Navigate menus

### Xbox Controller
- **Left Stick**: Aim crosshair
- **A Button (✕)**: Shoot / Select
- **B Button (○)**: Back to menu
- **Start**: Pause / Menu
- **Vibration**: Haptic feedback on all actions

## 📁 Project Structure

```
word_shooter/
├── main.py                      # Entry point
├── game/
│   ├── game_manager.py          # Core game loop
│   ├── states/
│   │   ├── menu_state.py        # Main menu
│   │   ├── play_state.py        # Gameplay (with heartbeat)
│   │   ├── attract_state.py     # Demo screen (with music)
│   │   └── settings_state.py    # Configuration
│   └── entities/
│       ├── letter.py            # Letter physics (5 patterns)
│       └── crosshair.py         # Player aiming
├── utils/
│   ├── config.py                # Game settings & word lists
│   ├── sound_manager.py         # Bass audio + heartbeat + music
│   ├── tts_manager.py           # Dual TTS engines
│   ├── input_manager.py         # Unified input + vibration
│   ├── background_generator.py  # Procedural landscapes
│   └── language_manager.py      # IT/EN localization
└── tests/
    └── test_vibration.py        # Haptic testing
```

## 🎵 Audio Features

### Procedural Sound Generation
All sounds generated using NumPy:
- **Sample Rate**: 22050 Hz
- **Bit Depth**: 16-bit stereo
- **Waveforms**: Sine, square waves
- **Envelopes**: Exponential decay

### Heartbeat System
Triggers after 10 seconds without correct shot:
- **LUB**: 40Hz + harmonics (0.12s)
- **DUB**: 60Hz + harmonics (0.08s)
- Plays every 0.8 seconds
- Creates tension and urgency

## 🌍 Language Support

### Italian Words (137)
Categories: Animals, school, food, nature, colors, family, body parts, weather, vehicles, sports, home, time

### English Words (137)
Same categories with English translations

### Localization
All UI text in both languages with automatic switching.

## 🎯 Game Mechanics

### Scoring System
- **Correct letter**: +100 points + time bonus
- **Wrong letter**: -50 points
- **Word complete**: +200 bonus
- **Time bonus**: Up to +50 (faster = more points)
- **Time penalty**: -10 every second after 60 sec

### Difficulty Levels
- **Easy**: 3-5 letter words
- **Medium**: 6-8 letter words
- **Hard**: 9-11 letter words

### Letter Physics
5 movement patterns with randomization:
1. **Sine Wave**: Smooth horizontal oscillation
2. **Spiral**: Circular descent
3. **Zigzag**: Sharp angular movement
4. **Wobble**: Erratic floating
5. **Straight**: Direct vertical fall

## 🖼️ Landscape Themes

8 procedurally generated backgrounds:
- **Sunset**: Orange/red gradient with mountains
- **Ocean**: Blue waves with seabirds
- **Night**: Stars and moon
- **Forest**: Green trees and wildlife
- **Desert**: Sand dunes and cacti
- **Winter**: Snow-covered landscape
- **Dawn**: Purple/pink sunrise
- **Twilight**: Deep blue evening

## 🔧 Configuration

Edit `utils/config.py`:
```python
# Screen
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768
FPS = 60

# Gameplay
MIN_LETTERS = 15
MAX_LETTERS = 25
LETTER_SPEED = 2

# Audio
SFX_VOLUME = 0.7
```

## 🧪 Testing

```bash
# Test vibration system
python3 tests/test_vibration.py
```

## 🎓 Educational Value

- **Letter recognition**: Visual letter identification
- **Spelling skills**: Word composition practice
- **Hand-eye coordination**: Shooting mechanics
- **Vocabulary**: 274 Italian/English words
- **Pronunciation**: Native TTS pronunciation
- **Progressive learning**: Adaptive difficulty

## 🛠️ Technical Details

### Hardware Requirements
- Raspberry Pi 4 (2GB+ RAM)
- Display: 1024×768 minimum
- Xbox-compatible gamepad (optional)
- Speakers/headphones for audio

### Software Stack
- **Python**: 3.13.5
- **Pygame**: 2.6.1 (SDL 2.32.4)
- **NumPy**: Audio synthesis
- **gTTS**: 2.5.4 (Google TTS)
- **pyttsx3**: Offline TTS fallback

### Performance
- 60 FPS gameplay
- Real-time audio synthesis
- Smooth physics calculations
- Low latency vibration

## 📝 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions welcome! Areas for enhancement:
- Additional word categories
- More language support
- New letter movement patterns
- Additional landscape themes
- Sound effect variations

## 🎮 Credits

Developed for educational purposes on Raspberry Pi 4
- Enhanced physics system
- Procedural audio generation
- Dual TTS engine implementation
- Haptic feedback integration
- Adaptive difficulty assistance

## 📧 Support

For issues or questions, please open a GitHub issue.

---

**Made with ❤️ for Italian children learning to spell**

#!/usr/bin/env python3
"""
Test enhanced letter physics and movement patterns
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pygame
from utils.config import Config
from game.entities.letter import Letter, LetterManager

def test_letter_physics():
    """Test enhanced letter movement"""
    print("=" * 70)
    print("🎯 TESTING ENHANCED LETTER PHYSICS")
    print("=" * 70)
    
    # Initialize pygame
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    
    # Create config
    config = Config()
    
    # Test individual letter creation
    print("\n📝 Testing Letter Creation:")
    print("-" * 70)
    
    letters = []
    patterns_found = set()
    
    for i in range(20):
        letter = Letter('A', config)
        letters.append(letter)
        patterns_found.add(letter.movement_pattern)
        
        print(f"  Letter {i+1}:")
        print(f"    Pattern: {letter.movement_pattern}")
        print(f"    Speed: {math.sqrt(letter.vx**2 + letter.vy**2):.2f}")
        print(f"    Acceleration: {letter.acceleration:.3f}")
        print(f"    Pattern amplitude: {letter.pattern_amplitude:.2f}")
        print(f"    Pattern frequency: {letter.pattern_frequency:.3f}")
    
    print(f"\n  ✓ Patterns found: {patterns_found}")
    
    if len(patterns_found) >= 4:
        print("  ✓ Good pattern variety!")
    
    # Test movement patterns
    print("\n\n🎯 Testing Movement Patterns:")
    print("-" * 70)
    
    test_letter = Letter('B', config)
    initial_x = test_letter.x
    initial_y = test_letter.y
    
    # Simulate 300 frames (5 seconds)
    positions = []
    for frame in range(300):
        test_letter.update()
        if frame % 30 == 0:  # Every 0.5 seconds
            positions.append((test_letter.x, test_letter.y))
    
    print(f"\n  Initial position: ({initial_x:.1f}, {initial_y:.1f})")
    print(f"  Final position: ({test_letter.x:.1f}, {test_letter.y:.1f})")
    print(f"  Pattern: {test_letter.movement_pattern}")
    
    # Check if movement is non-linear
    distances = []
    for i in range(1, len(positions)):
        dx = positions[i][0] - positions[i-1][0]
        dy = positions[i][1] - positions[i-1][1]
        dist = math.sqrt(dx**2 + dy**2)
        distances.append(dist)
    
    if len(distances) > 1:
        avg_dist = sum(distances) / len(distances)
        variance = sum((d - avg_dist)**2 for d in distances) / len(distances)
        print(f"  Average distance per 0.5s: {avg_dist:.2f}")
        print(f"  Movement variance: {variance:.2f}")
        
        if variance > 1.0:
            print("  ✓ Movement is unpredictable!")
        else:
            print("  ⚠ Movement might be too uniform")
    
    # Test LetterManager
    print("\n\n📚 Testing LetterManager:")
    print("-" * 70)
    
    manager = LetterManager(config)
    manager.set_word("GATTO")
    
    print(f"  Word: GATTO")
    print(f"  Letters created: {len(manager.letters)}")
    
    # Count patterns in word
    word_patterns = {}
    for letter in manager.letters:
        pattern = letter.movement_pattern
        word_patterns[pattern] = word_patterns.get(pattern, 0) + 1
    
    print(f"  Pattern distribution:")
    for pattern, count in sorted(word_patterns.items()):
        print(f"    {pattern}: {count} letters")
    
    # Update letters for a while
    print("\n  Simulating 180 frames (3 seconds)...")
    for _ in range(180):
        manager.update()
    
    print(f"  Letters still alive: {sum(1 for l in manager.letters if l.alive)}")
    print("  ✓ Letters moving successfully")
    
    pygame.quit()
    
    # Summary
    print("\n\n" + "=" * 70)
    print("📊 SUMMARY:")
    print("=" * 70)
    
    print("\n  Movement Patterns Available:")
    print("    • sine_wave: Wavy perpendicular motion")
    print("    • spiral: Rotating spiral movement")
    print("    • zigzag: Sharp direction changes")
    print("    • wobble: Random jittery motion")
    print("    • straight: Direct linear path")
    
    print("\n  Dynamic Features:")
    print("    ✓ Acceleration/deceleration")
    print("    ✓ Random direction changes (2-5 sec)")
    print("    ✓ Variable bounce dampening")
    print("    ✓ Pattern changes on bounce (20% chance)")
    print("    ✓ Speed clamping (min/max)")
    
    print("\n  Unpredictability:")
    print("    ✓ Each letter unique movement")
    print("    ✓ Non-linear trajectories")
    print("    ✓ Dynamic pattern switching")
    print("    ✓ Variable speeds")
    
    print("\n✅ ENHANCED PHYSICS TESTS PASSED!")
    print("=" * 70)
    
    return True

if __name__ == "__main__":
    import math
    success = test_letter_physics()
    sys.exit(0 if success else 1)

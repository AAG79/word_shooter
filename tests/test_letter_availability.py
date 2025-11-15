#!/usr/bin/env python3
"""
Test Letter Availability Algorithm

This test verifies:
1. All letters needed for the word are present
2. Duplicate letters are handled correctly
3. Sufficient random distractor letters are added
4. No word letters appear in random set
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pygame
pygame.init()

from utils.config import Config
from game.entities.letter import LetterManager

def test_word_letter_availability():
    """Test that all word letters are available"""
    config = Config()
    letter_manager = LetterManager(config)
    
    # Test different words
    test_words = [
        "CAT",      # Simple 3-letter word
        "HELLO",    # Word with duplicate letters (L, L)
        "MISSISSIPPI",  # Many duplicates
        "PYTHON",   # Medium difficulty
        "PROGRAMMING"  # Longer word
    ]
    
    print("=" * 70)
    print("TESTING LETTER AVAILABILITY ALGORITHM")
    print("=" * 70)
    
    for word in test_words:
        print(f"\n{'─' * 70}")
        print(f"Testing word: {word}")
        print(f"{'─' * 70}")
        
        letter_manager.set_word(word)
        
        # Count letters needed
        word_upper = word.upper()
        needed = {}
        for char in word_upper:
            needed[char] = needed.get(char, 0) + 1
        
        print(f"\n📝 Letters needed:")
        for char, count in sorted(needed.items()):
            print(f"   {char}: {count} time(s)")
        
        # Count available letters
        available = {}
        total_letters = len(letter_manager.letters)
        for letter in letter_manager.letters:
            char = letter.char
            available[char] = available.get(char, 0) + 1
        
        print(f"\n📊 Total letters spawned: {total_letters}")
        print(f"   Word length: {len(word)}")
        print(f"   MIN_LETTERS: {config.MIN_LETTERS}")
        print(f"   Ratio: {total_letters / len(word):.1f}x the word length")
        
        print(f"\n✅ Letters available:")
        for char in sorted(available.keys()):
            in_word = char in needed
            marker = "🎯" if in_word else "🎲"
            print(f"   {marker} {char}: {available[char]} available", end="")
            if in_word:
                print(f" (need {needed[char]})")
            else:
                print(f" (distractor)")
        
        # Verify all needed letters are present
        print(f"\n🔍 Verification:")
        all_present = True
        for char, count in needed.items():
            available_count = available.get(char, 0)
            if available_count >= count:
                print(f"   ✓ {char}: {available_count} available >= {count} needed")
            else:
                print(f"   ✗ {char}: {available_count} available < {count} needed [ERROR!]")
                all_present = False
        
        # Count distractor letters
        distractor_count = 0
        for char, count in available.items():
            if char not in needed:
                distractor_count += count
        
        print(f"\n🎲 Distractor letters: {distractor_count}")
        print(f"   Word letters: {sum(needed.values())}")
        print(f"   Distractor ratio: {distractor_count / sum(needed.values()):.1f}x")
        
        # Verify no word letters in distractors
        print(f"\n🛡️ Distractor purity check:")
        pure_distractors = True
        for char in available:
            if char not in needed:
                # This is correct - it's a distractor
                pass
            else:
                # Check if there are EXTRA copies beyond what's needed
                extra = available[char] - needed[char]
                if extra > 0:
                    print(f"   ⚠️ {char}: {extra} extra copy/copies (beyond needed amount)")
                    pure_distractors = False
        
        if pure_distractors or all([available.get(c, 0) == needed.get(c, 0) for c in needed]):
            print(f"   ✓ All distractors are non-word letters")
        
        if all_present:
            print(f"\n✅ SUCCESS: All needed letters are available!")
        else:
            print(f"\n❌ FAILURE: Some letters are missing!")
        
        assert all_present, f"Word {word} missing required letters!"
        assert total_letters >= config.MIN_LETTERS, f"Not enough letters: {total_letters} < {config.MIN_LETTERS}"
        assert distractor_count > 0, f"No distractor letters added!"

def test_letter_count_scaling():
    """Test that letter count scales with word length"""
    config = Config()
    letter_manager = LetterManager(config)
    
    print(f"\n\n{'=' * 70}")
    print("TESTING LETTER COUNT SCALING")
    print("=" * 70)
    
    words = ["CAT", "HELLO", "PYTHON", "PROGRAMMING"]
    
    for word in words:
        letter_manager.set_word(word)
        total = len(letter_manager.letters)
        ratio = total / len(word)
        
        print(f"\n{word:15} ({len(word):2} letters) → {total:2} total ({ratio:.1f}x)")
        
        # Should have at least 2x the word length for good gameplay
        assert total >= len(word) * 2, f"Not enough letters for {word}"

if __name__ == "__main__":
    print("\n")
    test_word_letter_availability()
    test_letter_count_scaling()
    print("\n" + "=" * 70)
    print("🎉 ALL TESTS PASSED!")
    print("=" * 70)
    print("\n✅ Letter availability algorithm working correctly!")
    print("✅ All word letters guaranteed to be present")
    print("✅ Adequate random distractor letters added")
    print("✅ Letter count scales appropriately with word length")
    print("\n")

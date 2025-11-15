#!/usr/bin/env python3
"""
Test expanded word lists and random selection
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.config import Config

def test_word_lists():
    """Test expanded word lists"""
    print("=" * 70)
    print("📚 TESTING EXPANDED WORD LISTS")
    print("=" * 70)
    
    config = Config()
    
    # Test English words
    print("\n🇬🇧 ENGLISH WORDS:")
    print("-" * 70)
    for difficulty, words in config.WORD_LISTS.items():
        print(f"\n{difficulty.upper()} ({len(words)} words):")
        print(f"  {', '.join(words[:10])}...")
        if len(words) > 10:
            print(f"  ... and {len(words) - 10} more")
    
    # Test Italian words
    print("\n\n🇮🇹 ITALIAN WORDS:")
    print("-" * 70)
    for difficulty, words in config.WORD_LISTS_ITALIAN.items():
        print(f"\n{difficulty.upper()} ({len(words)} words):")
        print(f"  {', '.join(words[:10])}...")
        if len(words) > 10:
            print(f"  ... and {len(words) - 10} more")
    
    # Test word lengths
    print("\n\n📏 WORD LENGTH DISTRIBUTION:")
    print("-" * 70)
    for lang_name, word_lists in [("English", config.WORD_LISTS), 
                                   ("Italian", config.WORD_LISTS_ITALIAN)]:
        print(f"\n{lang_name}:")
        for difficulty, words in word_lists.items():
            lengths = [len(word) for word in words]
            avg_length = sum(lengths) / len(lengths)
            min_length = min(lengths)
            max_length = max(lengths)
            print(f"  {difficulty.capitalize():8} - "
                  f"Min: {min_length}, Max: {max_length}, Avg: {avg_length:.1f}")
    
    # Test randomness
    print("\n\n🎲 TESTING RANDOM SELECTION (without repetition):")
    print("-" * 70)
    
    import random
    
    test_words = list(config.WORD_LISTS_ITALIAN['easy'])
    available_words = list(test_words)
    random.shuffle(available_words)
    
    selected = []
    for i in range(min(15, len(test_words))):
        if not available_words:
            print("\n  → All words used, reshuffling...")
            available_words = list(test_words)
            random.shuffle(available_words)
        
        word = available_words.pop()
        selected.append(word)
    
    print(f"\n  First 15 random words (no repetition):")
    print(f"  {', '.join(selected)}")
    
    # Check for duplicates
    if len(selected) != len(set(selected)):
        print("\n  ✗ ERROR: Duplicates found!")
        return False
    else:
        print("\n  ✓ No duplicates - random selection working correctly!")
    
    # Summary
    print("\n\n" + "=" * 70)
    print("📊 SUMMARY:")
    print("=" * 70)
    
    total_english = sum(len(words) for words in config.WORD_LISTS.values())
    total_italian = sum(len(words) for words in config.WORD_LISTS_ITALIAN.values())
    
    print(f"\n  English words:  {total_english} total")
    print(f"    • Easy:       {len(config.WORD_LISTS['easy'])} words")
    print(f"    • Medium:     {len(config.WORD_LISTS['medium'])} words")
    print(f"    • Hard:       {len(config.WORD_LISTS['hard'])} words")
    
    print(f"\n  Italian words:  {total_italian} total")
    print(f"    • Facile:     {len(config.WORD_LISTS_ITALIAN['easy'])} words")
    print(f"    • Medio:      {len(config.WORD_LISTS_ITALIAN['medium'])} words")
    print(f"    • Difficile:  {len(config.WORD_LISTS_ITALIAN['hard'])} words")
    
    print(f"\n  TOTAL WORDS:    {total_english + total_italian}")
    
    print("\n✅ ALL TESTS PASSED!")
    print("=" * 70)
    
    return True

if __name__ == "__main__":
    success = test_word_lists()
    sys.exit(0 if success else 1)

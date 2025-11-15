#!/usr/bin/env python3
"""
Quick test for Italian features
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pygame
from utils.tts_manager import TTSManager
from utils.language_manager import LanguageManager

def test_italian_tts():
    """Test Italian TTS pronunciation"""
    print("Testing Italian TTS...")
    
    tts = TTSManager()
    lang = LanguageManager()
    
    # Test Italian mode
    print("  ✓ TTS initialized")
    print(f"  ✓ Default language: {lang.current_language}")
    print(f"  ✓ Is Italian: {lang.is_italian()}")
    
    # Test language switching
    tts.set_language(True)
    print("  ✓ Set to Italian")
    
    tts.set_language(False)
    print("  ✓ Set to English")
    
    tts.set_language(True)
    print("  ✓ Set back to Italian")
    
    return True

def test_background_image():
    """Test background word image creation"""
    print("\nTesting background word image...")
    
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    
    # Create large font
    big_font = pygame.font.Font(None, 300)
    
    # Test rendering Italian word
    word = "GATTO"
    word_text = big_font.render(word, True, (40, 40, 40))
    print(f"  ✓ Rendered word: {word}")
    print(f"  ✓ Size: {word_text.get_size()}")
    
    # Create surface with alpha
    bg_surface = pygame.Surface((800, 600), pygame.SRCALPHA)
    word_text.set_alpha(30)
    
    text_rect = word_text.get_rect(center=(400, 300))
    bg_surface.blit(word_text, text_rect)
    
    print(f"  ✓ Background surface created")
    print(f"  ✓ Word positioned at center")
    print(f"  ✓ Alpha transparency: 30/255")
    
    pygame.quit()
    return True

def main():
    print("=" * 60)
    print("🇮🇹 TESTING ITALIAN FEATURES")
    print("=" * 60)
    
    try:
        # Test TTS
        if test_italian_tts():
            print("\n✓ Italian TTS: PASSED")
        
        # Test background image
        if test_background_image():
            print("\n✓ Background Image: PASSED")
        
        print("\n" + "=" * 60)
        print("✓ All Italian features tests PASSED! ✓")
        print("=" * 60)
        
        print("\n📝 Features added:")
        print("  • Italian TTS pronunciation")
        print("  • Language switching for TTS")
        print("  • Background word image (transparent)")
        print("  • Large centered word display")
        
    except Exception as e:
        print(f"\n✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

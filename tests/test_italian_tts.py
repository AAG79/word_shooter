#!/usr/bin/env python3
"""
Test Italian TTS pronunciation quality
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time
from utils.tts_manager import TTSManager

def test_italian_pronunciation():
    """Test Italian pronunciation with new TTS system"""
    print("=" * 70)
    print("🇮🇹 TESTING ITALIAN TTS PRONUNCIATION")
    print("=" * 70)
    
    try:
        # Initialize TTS
        tts = TTSManager()
        print(f"\n✓ TTS Manager initialized")
        print(f"  Engine: {tts.get_engine_info()}")
        print(f"  Language: {tts.current_language}")
        
        # Test words
        test_words = [
            "GATTO",      # cat
            "CANE",       # dog
            "SCUOLA",     # school
            "GELATO",     # ice cream
            "ARCOBALENO", # rainbow
        ]
        
        # Test letters
        test_letters = ["G", "A", "T", "O", "S", "C", "U", "L"]
        
        print("\n" + "-" * 70)
        print("📢 Testing Italian words pronunciation:")
        print("-" * 70)
        
        for word in test_words:
            print(f"\nSpeaking: {word}")
            tts.speak(f"Forma la parola: {word}", 'it')
            time.sleep(3)  # Wait for speech to complete
        
        print("\n" + "-" * 70)
        print("📢 Testing individual letters:")
        print("-" * 70)
        
        for letter in test_letters:
            print(f"\nSpeaking letter: {letter}")
            tts.speak_letter(letter)
            time.sleep(2)
        
        print("\n" + "-" * 70)
        print("📢 Testing game phrases:")
        print("-" * 70)
        
        phrases = [
            "Corretto!",
            "Lettera sbagliata. Riprova!",
            "Ottimo lavoro! Parola completata!",
            "Troppo lento!",
        ]
        
        for phrase in phrases:
            print(f"\nSpeaking: {phrase}")
            tts.speak(phrase, 'it')
            time.sleep(3)
        
        print("\n" + "=" * 70)
        print("✅ ITALIAN PRONUNCIATION TEST COMPLETE")
        print("=" * 70)
        
        print("\n📝 Summary:")
        print(f"  • Engine type: {tts.engine_type}")
        print(f"  • Words tested: {len(test_words)}")
        print(f"  • Letters tested: {len(test_letters)}")
        print(f"  • Phrases tested: {len(phrases)}")
        
        if tts.engine_type == 'gtts':
            print("\n✨ Using gTTS - Excellent Italian pronunciation!")
            print("  Benefits:")
            print("    ✓ Natural Italian voice")
            print("    ✓ Correct letter pronunciation")
            print("    ✓ Proper intonation")
            print("    ✓ Clear and understandable")
        else:
            print("\n📌 Using pyttsx3/espeak")
            print("  Note: gTTS provides better quality if internet available")
        
        return True
        
    except Exception as e:
        print(f"\n✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("\n⚠️  NOTE: This test will play audio")
    print("Make sure your volume is at a comfortable level\n")
    
    input("Press ENTER to start pronunciation test...")
    
    success = test_italian_pronunciation()
    sys.exit(0 if success else 1)

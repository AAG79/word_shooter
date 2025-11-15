"""
Enhanced Text-to-Speech Manager - Supports multiple TTS engines with Italian focus
"""

import threading
import queue
import os
import tempfile

class TTSManager:
    """Manages text-to-speech functionality with multiple engines"""
    
    def __init__(self):
        self.enabled = True
        self.tts_queue = queue.Queue()
        self.current_language = 'it'  # Default to Italian
        
        # Try engines in order of quality
        self.engine_type = None
        self.tts_engine = None
        self.gtts_available = False
        
        # Try gTTS first (best Italian quality)
        try:
            import gtts
            self.gtts_available = True
            self.engine_type = 'gtts'
            print("✓ gTTS initialized (best Italian quality)")
        except ImportError:
            print("gTTS not available - will use pyttsx3")
        
        # Initialize pyttsx3 as fallback or primary
        if not self.gtts_available:
            try:
                import pyttsx3
                self.tts_engine = pyttsx3.init()
                self.engine_type = 'pyttsx3'
                
                # Configure for Italian
                self._configure_pyttsx3_italian()
                print("✓ pyttsx3 initialized with Italian voice")
            except Exception as e:
                print(f"Warning: TTS initialization failed: {e}")
                self.enabled = False
        
        # Start TTS thread
        if self.enabled:
            self.tts_thread = threading.Thread(target=self._tts_worker, daemon=True)
            self.tts_thread.start()
    
    def _configure_pyttsx3_italian(self):
        """Configure pyttsx3 for best Italian pronunciation"""
        if not self.tts_engine:
            return
        
        try:
            # Set speech rate (slower for better clarity)
            self.tts_engine.setProperty('rate', 140)  # Slower than default
            self.tts_engine.setProperty('volume', 0.9)
            
            # Find and set Italian voice
            voices = self.tts_engine.getProperty('voices')
            italian_voice = None
            
            # Look for Italian voice - check ID first (more reliable)
            for voice in voices:
                # Check for roa/it (Romance/Italian) or it language code
                if voice.id == 'roa/it' or voice.id.startswith('it'):
                    italian_voice = voice
                    break
            
            # If not found by ID, check languages attribute
            if not italian_voice:
                for voice in voices:
                    if hasattr(voice, 'languages') and voice.languages:
                        if 'it' in voice.languages or any('it' in str(lang).lower() for lang in voice.languages):
                            italian_voice = voice
                            break
            
            if italian_voice:
                self.tts_engine.setProperty('voice', italian_voice.id)
                print(f"  Using voice: {italian_voice.name} ({italian_voice.id})")
            else:
                print("  Warning: Italian voice not found, using default")
        except Exception as e:
            print(f"  Warning: Could not configure Italian voice: {e}")
    
    def _tts_worker(self):
        """Worker thread for TTS"""
        while True:
            try:
                text, language = self.tts_queue.get()
                if text:
                    if self.engine_type == 'gtts':
                        self._speak_gtts(text, language)
                    elif self.engine_type == 'pyttsx3':
                        self._speak_pyttsx3(text, language)
                self.tts_queue.task_done()
            except Exception as e:
                print(f"TTS worker error: {e}")
    
    def _speak_gtts(self, text, language):
        """Speak using gTTS (best quality, requires internet)"""
        try:
            from gtts import gTTS
            import pygame
            
            # Use Italian or English
            lang_code = 'it' if language == 'it' else 'en'
            
            # Create temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as fp:
                temp_file = fp.name
            
            # Generate speech
            tts = gTTS(text=text, lang=lang_code, slow=False)
            tts.save(temp_file)
            
            # Play using pygame
            pygame.mixer.init()
            pygame.mixer.music.load(temp_file)
            pygame.mixer.music.play()
            
            # Wait for completion
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            
            # Cleanup
            pygame.mixer.music.unload()
            os.unlink(temp_file)
            
        except Exception as e:
            # Fallback to pyttsx3 if gTTS fails (no internet, etc.)
            print(f"gTTS failed ({e}), falling back to pyttsx3")
            if not self.tts_engine:
                import pyttsx3
                self.tts_engine = pyttsx3.init()
                self._configure_pyttsx3_italian()
            self._speak_pyttsx3(text, language)
    
    def _speak_pyttsx3(self, text, language):
        """Speak using pyttsx3"""
        if not self.tts_engine:
            return
        
        try:
            # Ensure correct voice for language
            if language != self.current_language:
                self.set_language(language == 'it')
            
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            print(f"pyttsx3 error: {e}")
    
    def speak(self, text, language=None):
        """Queue text to be spoken"""
        if not self.enabled or not text:
            return
        
        # Use current language if not specified
        if language is None:
            language = self.current_language
        
        try:
            # Clear queue to avoid backlog
            while not self.tts_queue.empty():
                try:
                    self.tts_queue.get_nowait()
                except:
                    break
            
            self.tts_queue.put((text, language))
        except Exception as e:
            print(f"Speak queue error: {e}")
    
    def speak_letter(self, letter):
        """Speak a letter in current language"""
        self.speak(letter, self.current_language)
    
    def toggle(self):
        """Toggle TTS on/off"""
        self.enabled = not self.enabled
        return self.enabled
    
    def _set_italian_voice(self):
        """Set Italian voice for TTS"""
        if not self.tts_engine:
            return
        
        try:
            voices = self.tts_engine.getProperty('voices')
            # Look for Italian voice - check ID first
            for voice in voices:
                if voice.id == 'roa/it' or voice.id.startswith('it'):
                    self.tts_engine.setProperty('voice', voice.id)
                    self.current_language = 'it'
                    print(f"  Switched to Italian voice: {voice.name}")
                    return
            
            # Check languages attribute
            for voice in voices:
                if hasattr(voice, 'languages') and voice.languages:
                    if 'it' in voice.languages or any('it' in str(lang).lower() for lang in voice.languages):
                        self.tts_engine.setProperty('voice', voice.id)
                        self.current_language = 'it'
                        print(f"  Switched to Italian voice: {voice.name}")
                        return
            
            print("  Warning: No Italian voice found, using default")
        except Exception as e:
            print(f"Error setting Italian voice: {e}")
    
    def _set_english_voice(self):
        """Set English voice for TTS"""
        if not self.tts_engine:
            return
        
        try:
            voices = self.tts_engine.getProperty('voices')
            # Look for English voice - prefer GB or US
            for voice in voices:
                if voice.id in ['gmw/en', 'gmw/en-gb', 'gmw/en-us']:
                    self.tts_engine.setProperty('voice', voice.id)
                    self.current_language = 'en'
                    print(f"  Switched to English voice: {voice.name}")
                    return
            
            # Check languages attribute
            for voice in voices:
                if hasattr(voice, 'languages') and voice.languages:
                    if any('en' in str(lang).lower() for lang in voice.languages):
                        self.tts_engine.setProperty('voice', voice.id)
                        self.current_language = 'en'
                        print(f"  Switched to English voice: {voice.name}")
                        return
            
            # Use first available voice
            if voices:
                self.tts_engine.setProperty('voice', voices[0].id)
                self.current_language = 'en'
                print(f"  Using default voice: {voices[0].name}")
        except Exception as e:
            print(f"Error setting English voice: {e}")
    
    def set_language(self, is_italian):
        """Set TTS language"""
        target_lang = 'it' if is_italian else 'en'
        
        # Only change if different
        if target_lang == self.current_language:
            return
        
        self.current_language = target_lang
        
        # For pyttsx3, change voice
        if self.engine_type == 'pyttsx3' and self.tts_engine:
            if is_italian:
                self._set_italian_voice()
            else:
                self._set_english_voice()
        
        # gTTS handles language per-request
    
    def get_engine_info(self):
        """Get information about current TTS engine"""
        if self.engine_type == 'gtts':
            return "gTTS (Google Text-to-Speech) - Excellent Italian quality"
        elif self.engine_type == 'pyttsx3':
            return "pyttsx3 (espeak) - Offline Italian support"
        else:
            return "No TTS engine available"

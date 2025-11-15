"""
Language Manager - Handles game text localization
"""

class LanguageManager:
    """Manages game text in multiple languages"""
    
    def __init__(self):
        self.current_language = 'italian'  # Default language
        
        # Italian translations
        self.italian = {
            # Game title and menu
            'title': 'CACCIA ALLE LETTERE',
            'subtitle': 'Spara alle lettere per formare le parole!',
            'easy': 'Facile',
            'medium': 'Medio',
            'hard': 'Difficile',
            'start': 'Premi INVIO o A per iniziare',
            'quit': 'Premi ESC o B per uscire',
            'language': 'Lingua: ITALIANO (Premi L per cambiare)',
            
            # Controls
            'use_mouse': 'Usa MOUSE o JOYSTICK per mirare',
            'click_shoot': 'CLICK SINISTRO o TASTO A per sparare',
            'spell_order': 'Forma la parola nell\'ordine giusto!',
            'joystick_connected': '🎮 Joystick collegato!',
            
            # Gameplay
            'score': 'Punteggio',
            'lives': 'Vite',
            'level': 'Livello',
            'words': 'Parole',
            'spell_word': 'Forma la parola',
            
            # Feedback
            'correct': 'Corretto!',
            'wrong': 'Lettera sbagliata. Riprova!',
            'too_slow': 'Troppo lento! -10',
            'word_complete': 'Parola completata!',
            'great_job': 'Ottimo lavoro! Parola completata!',
            'missed': 'Mancato!',
            
            # Game over
            'game_over': 'FINE GIOCO',
            'final_score': 'Punteggio Finale',
            'level_reached': 'Livello Raggiunto',
            'words_completed': 'Parole Completate',
            'press_enter': 'Premi INVIO per tornare al menu',
            'press_esc': 'Premi ESC per uscire',
            
            # Attract screen
            'press_any_key': 'PREMI UN TASTO PER INIZIARE',
            'italian_words': 'Parole Italiane',
            'voice': 'Guida Vocale',
            'joypad': 'Supporto Joypad',
            'difficulty': 'Difficoltà',
            
            # Instructions
            'esc_menu': 'ESC: Menu',
            'click_shoot_short': 'Click: Spara',
            'spell_in_order': 'Forma la parola nell\'ordine!',
            
            # TTS
            'tts_spell_word': 'Forma la parola',
            'tts_correct': 'Corretto',
            'tts_wrong': 'Sbagliato',
            'tts_word_complete': 'Ottimo lavoro! Parola completata!',
            'tts_game_over': 'Fine gioco',
        }
        
        # English translations
        self.english = {
            # Game title and menu
            'title': 'WORD SHOOTER',
            'subtitle': 'Shoot letters to spell words!',
            'easy': 'Easy',
            'medium': 'Medium',
            'hard': 'Hard',
            'start': 'Press ENTER or A to start',
            'quit': 'Press ESC or B to quit',
            'language': 'Language: ENGLISH (Press L to change)',
            
            # Controls
            'use_mouse': 'Use MOUSE or JOYSTICK to aim',
            'click_shoot': 'LEFT CLICK or A BUTTON to shoot',
            'spell_order': 'Spell the word in order!',
            'joystick_connected': '🎮 Joystick connected!',
            
            # Gameplay
            'score': 'Score',
            'lives': 'Lives',
            'level': 'Level',
            'words': 'Words',
            'spell_word': 'Spell the word',
            
            # Feedback
            'correct': 'Correct!',
            'wrong': 'Wrong letter. Try again!',
            'too_slow': 'Too slow! -10',
            'word_complete': 'Word Complete!',
            'great_job': 'Great job! Word complete!',
            'missed': 'Missed!',
            
            # Game over
            'game_over': 'GAME OVER',
            'final_score': 'Final Score',
            'level_reached': 'Level Reached',
            'words_completed': 'Words Completed',
            'press_enter': 'Press ENTER to return to menu',
            'press_esc': 'Press ESC to quit',
            
            # Attract screen
            'press_any_key': 'PRESS ANY KEY TO START',
            'italian_words': 'Italian Words',
            'voice': 'Voice Guidance',
            'joypad': 'Gamepad Support',
            'difficulty': 'Difficulty',
            
            # Instructions
            'esc_menu': 'ESC: Menu',
            'click_shoot_short': 'Click: Shoot',
            'spell_in_order': 'Spell the word in order!',
            
            # TTS
            'tts_spell_word': 'Spell the word',
            'tts_correct': 'Correct',
            'tts_wrong': 'Wrong letter. Try again',
            'tts_word_complete': 'Great job! Word complete!',
            'tts_game_over': 'Game over',
        }
    
    def get(self, key):
        """Get translated text for current language"""
        if self.current_language == 'italian':
            return self.italian.get(key, key)
        else:
            return self.english.get(key, key)
    
    def toggle_language(self):
        """Switch between Italian and English"""
        if self.current_language == 'italian':
            self.current_language = 'english'
        else:
            self.current_language = 'italian'
        return self.current_language
    
    def get_language_name(self):
        """Get current language name"""
        return self.current_language.upper()
    
    def is_italian(self):
        """Check if current language is Italian"""
        return self.current_language == 'italian'

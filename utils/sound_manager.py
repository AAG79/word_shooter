"""
Sound Manager - Handles audio playback
"""

import pygame
import os

class SoundManager:
    """Manages game audio and sound effects"""
    
    def __init__(self, config):
        self.config = config
        self.sounds = {}
        self.music_enabled = True
        self.sfx_enabled = True
        self.attract_music = None
        self.music_playing = False
        
        # Initialize sound system
        try:
            pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            self.sound_available = True
        except:
            self.sound_available = False
            print("Warning: Sound system not available")
        
        if self.sound_available:
            self.create_sound_effects()
            self.create_attract_music()
    
    def create_sound_effects(self):
        """Create sound effects using tone generation"""
        try:
            import numpy as np
            
            # Create bass-enhanced sound effects
            self.sounds['shoot'] = self.generate_bass_shot()
            self.sounds['correct'] = self.generate_bass_melody([523, 659, 784], 0.15)
            self.sounds['wrong'] = self.generate_bass_tone(150, 0.3)
            self.sounds['complete'] = self.generate_bass_melody([523, 659, 784, 1047], 0.2)
            self.sounds['tick'] = self.generate_bass_tone(1200, 0.05, bass_freq=300)
            self.sounds['game_over'] = self.generate_bass_tone(110, 0.5, bass_freq=55)
            self.sounds['heartbeat'] = self.generate_heartbeat()
        except:
            print("Warning: Could not generate sound effects")
            self.sounds = {}
    
    def generate_tone(self, frequency, duration, wave_type='sine'):
        """Generate a tone"""
        try:
            import numpy as np
            sample_rate = 22050
            n_samples = int(duration * sample_rate)
            
            t = np.linspace(0, duration, n_samples, False)
            
            if wave_type == 'sine':
                wave = np.sin(2 * np.pi * frequency * t)
            elif wave_type == 'square':
                wave = np.sign(np.sin(2 * np.pi * frequency * t))
            else:
                wave = np.sin(2 * np.pi * frequency * t)
            
            # Apply envelope
            envelope = np.exp(-3 * t / duration)
            wave = wave * envelope
            
            # Scale to 16-bit
            wave = (wave * 32767).astype(np.int16)
            stereo_wave = np.column_stack((wave, wave))
            
            return pygame.sndarray.make_sound(stereo_wave)
        except:
            return None
    
    def generate_melody(self, notes, note_duration):
        """Generate a melody"""
        try:
            import numpy as np
            sample_rate = 22050
            
            full_wave = np.array([], dtype=np.int16)
            
            for freq in notes:
                n_samples = int(note_duration * sample_rate)
                t = np.linspace(0, note_duration, n_samples, False)
                wave = np.sin(2 * np.pi * freq * t)
                
                envelope = np.exp(-2 * t / note_duration)
                wave = wave * envelope
                wave = (wave * 32767).astype(np.int16)
                full_wave = np.concatenate([full_wave, wave])
            
            stereo_wave = np.column_stack((full_wave, full_wave))
            return pygame.sndarray.make_sound(stereo_wave)
        except:
            return None
    
    def generate_bass_tone(self, frequency, duration, bass_freq=None, wave_type='sine'):
        """Generate a tone with bass layer for richer sound"""
        try:
            import numpy as np
            sample_rate = 22050
            n_samples = int(duration * sample_rate)
            
            t = np.linspace(0, duration, n_samples, False)
            
            # Main frequency
            if wave_type == 'sine':
                wave = np.sin(2 * np.pi * frequency * t)
            elif wave_type == 'square':
                wave = np.sign(np.sin(2 * np.pi * frequency * t))
            else:
                wave = np.sin(2 * np.pi * frequency * t)
            
            # Add bass layer (octave down or custom)
            if bass_freq is None:
                bass_freq = frequency / 2
            bass = np.sin(2 * np.pi * bass_freq * t) * 0.6
            
            # Combine with bass dominant
            combined = wave * 0.5 + bass * 0.5
            
            # Apply envelope
            envelope = np.exp(-3 * t / duration)
            combined = combined * envelope
            
            # Scale to 16-bit
            combined = (combined * 32767 * 0.8).astype(np.int16)
            stereo_wave = np.column_stack((combined, combined))
            
            return pygame.sndarray.make_sound(stereo_wave)
        except:
            return None
    
    def generate_bass_shot(self):
        """Generate punchy bass-heavy shoot sound"""
        try:
            import numpy as np
            sample_rate = 22050
            duration = 0.12
            n_samples = int(duration * sample_rate)
            
            t = np.linspace(0, duration, n_samples, False)
            
            # Deep bass punch at 80Hz
            bass = np.sin(2 * np.pi * 80 * t) * 0.7
            
            # Mid punch at 400Hz
            mid = np.sin(2 * np.pi * 400 * t) * 0.4
            
            # High click at 2000Hz for attack
            high = np.sin(2 * np.pi * 2000 * t) * 0.2
            
            # Combine layers
            combined = bass + mid + high
            
            # Fast attack, quick decay envelope
            envelope = np.exp(-15 * t / duration)
            combined = combined * envelope
            
            # Scale to 16-bit
            combined = (combined * 32767 * 0.9).astype(np.int16)
            stereo_wave = np.column_stack((combined, combined))
            
            return pygame.sndarray.make_sound(stereo_wave)
        except:
            return None
    
    def generate_bass_melody(self, notes, note_duration):
        """Generate a melody with bass layer"""
        try:
            import numpy as np
            sample_rate = 22050
            
            full_wave = np.array([], dtype=np.int16)
            
            for freq in notes:
                n_samples = int(note_duration * sample_rate)
                t = np.linspace(0, note_duration, n_samples, False)
                
                # Main melody
                melody = np.sin(2 * np.pi * freq * t) * 0.6
                
                # Bass layer (octave down)
                bass = np.sin(2 * np.pi * (freq / 2) * t) * 0.4
                
                # Combine
                wave = melody + bass
                
                # Envelope
                envelope = np.exp(-2 * t / note_duration)
                wave = wave * envelope
                wave = (wave * 32767 * 0.8).astype(np.int16)
                full_wave = np.concatenate([full_wave, wave])
            
            stereo_wave = np.column_stack((full_wave, full_wave))
            return pygame.sndarray.make_sound(stereo_wave)
        except:
            return None
    
    def generate_heartbeat(self):
        """Generate realistic heartbeat sound (lub-dub)"""
        try:
            import numpy as np
            sample_rate = 22050
            
            # Total duration for one complete heartbeat cycle
            total_duration = 0.8
            total_samples = int(total_duration * sample_rate)
            
            # Create complete heartbeat waveform
            heartbeat = np.zeros(total_samples)
            
            # First beat (LUB) - stronger, lower frequency
            lub_duration = 0.12
            lub_samples = int(lub_duration * sample_rate)
            t_lub = np.linspace(0, lub_duration, lub_samples, False)
            
            # Deep bass thump (40Hz fundamental + harmonics)
            lub = np.sin(2 * np.pi * 40 * t_lub) * 0.8
            lub += np.sin(2 * np.pi * 80 * t_lub) * 0.3
            lub += np.sin(2 * np.pi * 120 * t_lub) * 0.15
            
            # Sharp attack, quick decay envelope for LUB
            envelope_lub = np.exp(-8 * t_lub / lub_duration)
            lub = lub * envelope_lub
            
            # Second beat (DUB) - softer, slightly higher
            dub_duration = 0.08
            dub_samples = int(dub_duration * sample_rate)
            t_dub = np.linspace(0, dub_duration, dub_samples, False)
            
            # Higher fundamental for DUB (60Hz)
            dub = np.sin(2 * np.pi * 60 * t_dub) * 0.5
            dub += np.sin(2 * np.pi * 120 * t_dub) * 0.2
            
            # Softer envelope for DUB
            envelope_dub = np.exp(-10 * t_dub / dub_duration)
            dub = dub * envelope_dub
            
            # Place beats in the waveform
            # LUB at start
            heartbeat[:lub_samples] = lub
            
            # DUB after short pause (0.15s after LUB starts)
            dub_start = int(0.15 * sample_rate)
            dub_end = dub_start + dub_samples
            if dub_end <= total_samples:
                heartbeat[dub_start:dub_end] = dub
            
            # Convert to 16-bit
            heartbeat = (heartbeat * 32767 * 0.85).astype(np.int16)
            
            # Stereo with slight phase difference for realism
            left = heartbeat
            right = np.roll(heartbeat, 20)
            stereo_wave = np.column_stack((left, right))
            
            return pygame.sndarray.make_sound(stereo_wave)
        except:
            return None
    
    def create_attract_music(self):
        """Create catchy looping music for attract screen"""
        try:
            import numpy as np
            sample_rate = 22050
            
            # Chord progression: C-Am-F-G (I-vi-IV-V)
            # Using pentatonic melody over bass chords
            
            chord_duration = 1.0
            melody_note_duration = 0.25
            
            # Bass notes (root of each chord)
            bass_notes = [131, 220, 175, 196]  # C3, A3, F3, G3
            
            # Melody notes (pentatonic scale)
            melody_patterns = [
                [523, 659, 784, 659],  # C5, E5, G5, E5
                [440, 523, 659, 523],  # A4, C5, E5, C5
                [349, 440, 523, 440],  # F4, A4, C5, A4
                [392, 494, 587, 494]   # G4, B4, D5, B4
            ]
            
            full_wave = np.array([], dtype=np.int16)
            
            # Generate each chord with melody
            for bass_freq, melody_pattern in zip(bass_notes, melody_patterns):
                chord_samples = int(chord_duration * sample_rate)
                t_chord = np.linspace(0, chord_duration, chord_samples, False)
                
                # Bass line (sustained)
                bass = np.sin(2 * np.pi * bass_freq * t_chord) * 0.3
                
                # Add bass harmonics for richness
                bass += np.sin(2 * np.pi * bass_freq * 2 * t_chord) * 0.15
                
                # Create melody overlay
                melody = np.zeros(chord_samples)
                samples_per_note = chord_samples // len(melody_pattern)
                
                for i, mel_freq in enumerate(melody_pattern):
                    start = i * samples_per_note
                    end = start + samples_per_note
                    t_note = np.linspace(0, melody_note_duration, samples_per_note, False)
                    
                    # Melody note with envelope
                    note = np.sin(2 * np.pi * mel_freq * t_note)
                    envelope = np.exp(-4 * t_note / melody_note_duration)
                    melody[start:end] = note * envelope * 0.25
                
                # Combine bass and melody
                combined = bass + melody
                
                # Convert to 16-bit
                combined = (combined * 32767 * 0.85).astype(np.int16)
                full_wave = np.concatenate([full_wave, combined])
            
            # Make stereo with slight delay for width
            left = full_wave
            right = np.roll(full_wave, 50)  # Slight delay for stereo width
            stereo_wave = np.column_stack((left, right))
            
            self.attract_music = pygame.sndarray.make_sound(stereo_wave)
        except Exception as e:
            print(f"Warning: Could not generate attract music: {e}")
            self.attract_music = None
    
    def play_sound(self, sound_name):
        """Play a sound effect"""
        if not self.sfx_enabled or not self.sound_available:
            return
        
        if sound_name in self.sounds and self.sounds[sound_name]:
            try:
                channel = self.sounds[sound_name].play()
                if channel:
                    channel.set_volume(self.config.SFX_VOLUME)
            except:
                pass
    
    def play_shoot(self):
        """Play shoot sound"""
        self.play_sound('shoot')
    
    def play_correct(self):
        """Play correct sound"""
        self.play_sound('correct')
    
    def play_wrong(self):
        """Play wrong sound"""
        self.play_sound('wrong')
    
    def play_complete(self):
        """Play word complete sound"""
        self.play_sound('complete')
    
    def play_tick(self):
        """Play tick sound"""
        self.play_sound('tick')
    
    def play_game_over(self):
        """Play game over sound"""
        self.play_sound('game_over')
    
    def play_heartbeat(self):
        """Play heartbeat sound"""
        self.play_sound('heartbeat')
    
    def play_attract_music(self):
        """Start playing attract screen music in loop"""
        if not self.music_enabled or not self.sound_available or not self.attract_music:
            return
        
        try:
            # Play on loop with slight pause between loops
            channel = self.attract_music.play(loops=-1)
            if channel:
                channel.set_volume(0.4)  # Quieter background music
            self.music_playing = True
        except:
            pass
    
    def stop_attract_music(self):
        """Stop attract screen music"""
        if self.sound_available and self.attract_music:
            try:
                self.attract_music.stop()
                self.music_playing = False
            except:
                pass
    
    def stop_all(self):
        """Stop all sounds"""
        if self.sound_available:
            pygame.mixer.stop()
            self.music_playing = False

"""
Input Manager - Unified keyboard and joypad input
"""

import pygame

class InputManager:
    """Manages keyboard and joypad input"""
    
    def __init__(self):
        self.joystick = None
        self.joystick_count = 0
        
        # Initialize joystick
        pygame.joystick.init()
        self.joystick_count = pygame.joystick.get_count()
        
        if self.joystick_count > 0:
            self.joystick = pygame.joystick.Joystick(0)
            self.joystick.init()
            print(f"Joystick connected: {self.joystick.get_name()}")
            
            # Check for rumble support
            try:
                # Try to initialize rumble (haptic feedback)
                if hasattr(self.joystick, 'rumble'):
                    # Modern pygame with rumble support
                    self.has_rumble = True
                    print("✓ Vibration support available")
                else:
                    self.has_rumble = False
                    print("✗ Vibration not supported by this controller")
            except:
                self.has_rumble = False
                print("✗ Vibration support not available")
        else:
            print("No joystick detected - using keyboard/mouse only")
            self.has_rumble = False
        
        # Joystick state
        self.joy_x = 0.0
        self.joy_y = 0.0
        self.cursor_x = 500
        self.cursor_y = 350
        self.cursor_speed = 8.0
        
        # Button state
        self.shoot_pressed = False
        self.shoot_just_pressed = False
        self.last_shoot_state = False
    
    def update(self, screen_width, screen_height):
        """Update input state"""
        if not self.joystick:
            return
        
        # Read analog stick
        self.joy_x = self.joystick.get_axis(0)  # Left stick X
        self.joy_y = self.joystick.get_axis(1)  # Left stick Y
        
        # Apply deadzone
        deadzone = 0.15
        if abs(self.joy_x) < deadzone:
            self.joy_x = 0
        if abs(self.joy_y) < deadzone:
            self.joy_y = 0
        
        # Update cursor position
        self.cursor_x += self.joy_x * self.cursor_speed
        self.cursor_y += self.joy_y * self.cursor_speed
        
        # Clamp to screen
        self.cursor_x = max(0, min(screen_width, self.cursor_x))
        self.cursor_y = max(0, min(screen_height, self.cursor_y))
        
        # Read shoot button (A button = button 0, or trigger)
        self.last_shoot_state = self.shoot_pressed
        
        try:
            # Button 0 (A/X) or Right Trigger (axis 5)
            button_pressed = self.joystick.get_button(0)
            
            # Also check trigger
            trigger = 0
            if self.joystick.get_numaxes() >= 6:
                trigger = self.joystick.get_axis(5)  # Right trigger
            
            self.shoot_pressed = button_pressed or trigger > 0.5
            self.shoot_just_pressed = self.shoot_pressed and not self.last_shoot_state
        except:
            self.shoot_pressed = False
            self.shoot_just_pressed = False
    
    def get_cursor_pos(self):
        """Get current cursor position"""
        if self.joystick:
            return (int(self.cursor_x), int(self.cursor_y))
        else:
            return pygame.mouse.get_pos()
    
    def is_shoot_pressed(self):
        """Check if shoot button is pressed"""
        return self.shoot_just_pressed
    
    def has_joystick(self):
        """Check if joystick is connected"""
        return self.joystick is not None
    
    def get_menu_direction(self, events):
        """Get menu navigation direction from keyboard or joypad"""
        direction = 0
        
        # Keyboard
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    direction = -1
                elif event.key == pygame.K_DOWN:
                    direction = 1
        
        # Joypad D-pad or analog stick
        if self.joystick:
            # Check D-pad (hat)
            if self.joystick.get_numhats() > 0:
                hat = self.joystick.get_hat(0)
                if hat[1] > 0:
                    direction = -1
                elif hat[1] < 0:
                    direction = 1
            
            # Check analog stick (with threshold to prevent accidental movement)
            if direction == 0:
                stick_y = self.joystick.get_axis(1)
                if stick_y < -0.7:
                    direction = -1
                elif stick_y > 0.7:
                    direction = 1
        
        return direction
    
    def is_select_pressed(self, events):
        """Check if select/confirm pressed"""
        # Keyboard
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return True
        
        # Joypad
        if self.joystick:
            # A button (0) or Start button (7)
            try:
                if self.joystick.get_button(0) or self.joystick.get_button(7):
                    return True
            except:
                pass
        
        return False
    
    def is_back_pressed(self, events):
        """Check if back/escape pressed"""
        # Keyboard
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return True
        
        # Joypad B button (1) or Back button (6)
        if self.joystick:
            try:
                if self.joystick.get_button(1) or self.joystick.get_button(6):
                    return True
            except:
                pass
        
        return False
    
    def is_any_button_pressed(self):
        """Check if any joypad button is pressed"""
        if not self.joystick:
            return False
        
        try:
            # Check all buttons
            num_buttons = self.joystick.get_numbuttons()
            for i in range(num_buttons):
                if self.joystick.get_button(i):
                    return True
            
            # Check triggers
            if self.joystick.get_numaxes() >= 6:
                if self.joystick.get_axis(5) > 0.5:  # Right trigger
                    return True
                if self.joystick.get_numaxes() >= 3 and self.joystick.get_axis(2) > 0.5:  # Left trigger
                    return True
        except:
            pass
        
        return False
    
    def vibrate(self, low_frequency=0.5, high_frequency=0.5, duration=100):
        """
        Trigger controller vibration/rumble
        
        Args:
            low_frequency: Low frequency motor intensity (0.0-1.0)
            high_frequency: High frequency motor intensity (0.0-1.0)
            duration: Duration in milliseconds
        """
        if not self.joystick or not self.has_rumble:
            return False
        
        try:
            # Try pygame 2.0+ rumble method
            if hasattr(self.joystick, 'rumble'):
                self.joystick.rumble(low_frequency, high_frequency, duration)
                return True
        except Exception as e:
            # Silently fail if vibration not supported
            pass
        
        return False
    
    def stop_vibration(self):
        """Stop any ongoing vibration"""
        if self.joystick and self.has_rumble:
            try:
                if hasattr(self.joystick, 'stop_rumble'):
                    self.joystick.stop_rumble()
                elif hasattr(self.joystick, 'rumble'):
                    self.joystick.rumble(0, 0, 0)
            except:
                pass

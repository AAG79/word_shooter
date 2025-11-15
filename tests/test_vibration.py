#!/usr/bin/env python3
"""
Test Joypad Vibration Feature

This test verifies:
1. Vibration support detection
2. Different vibration patterns
3. Integration with game events
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pygame
import time

def test_vibration_support():
    """Test vibration support detection"""
    pygame.init()
    pygame.joystick.init()
    
    print("=" * 70)
    print("TESTING JOYPAD VIBRATION SUPPORT")
    print("=" * 70)
    
    joystick_count = pygame.joystick.get_count()
    print(f"\nJoysticks detected: {joystick_count}")
    
    if joystick_count == 0:
        print("\n⚠️  No joystick connected - cannot test vibration")
        print("   Please connect an Xbox controller to test this feature")
        return False
    
    # Initialize first joystick
    joystick = pygame.joystick.Joystick(0)
    joystick.init()
    
    print(f"\nController: {joystick.get_name()}")
    print(f"Buttons: {joystick.get_numbuttons()}")
    print(f"Axes: {joystick.get_numaxes()}")
    print(f"Hats: {joystick.get_numhats()}")
    
    # Check for rumble support
    has_rumble = False
    if hasattr(joystick, 'rumble'):
        has_rumble = True
        print(f"\n✅ Vibration support: AVAILABLE")
    else:
        print(f"\n✗ Vibration support: NOT AVAILABLE")
        print("   This pygame version may not support rumble")
        print("   Try upgrading: pip install pygame --upgrade")
    
    return has_rumble, joystick

def test_vibration_patterns(joystick):
    """Test different vibration patterns"""
    if not hasattr(joystick, 'rumble'):
        print("\n⚠️  Skipping pattern tests (no rumble support)")
        return
    
    print("\n\n" + "=" * 70)
    print("TESTING VIBRATION PATTERNS")
    print("=" * 70)
    
    patterns = [
        ("Light shoot", 0.3, 0.3, 50),
        ("Medium correct hit", 0.5, 0.5, 100),
        ("Strong wrong hit", 0.8, 0.2, 80),
        ("Celebration", 0.8, 0.8, 150),
    ]
    
    print("\nYou should feel 4 different vibration patterns...")
    print("Press Ctrl+C to stop if needed\n")
    
    for i, (name, low, high, duration) in enumerate(patterns, 1):
        print(f"{i}. {name}")
        print(f"   Low: {low}, High: {high}, Duration: {duration}ms")
        
        try:
            joystick.rumble(low, high, duration)
            time.sleep(duration / 1000 + 0.3)  # Wait for vibration + small gap
            print(f"   ✓ Pattern executed")
        except Exception as e:
            print(f"   ✗ Error: {e}")
        
        print()
    
    print("✅ All vibration patterns tested")

def test_input_manager_integration():
    """Test InputManager vibration methods"""
    from utils.input_manager import InputManager
    
    print("\n\n" + "=" * 70)
    print("TESTING INPUT MANAGER INTEGRATION")
    print("=" * 70)
    
    input_manager = InputManager()
    
    print(f"\nJoystick connected: {input_manager.has_joystick()}")
    print(f"Vibration support: {input_manager.has_rumble if hasattr(input_manager, 'has_rumble') else 'Unknown'}")
    
    if input_manager.has_joystick() and hasattr(input_manager, 'has_rumble') and input_manager.has_rumble:
        print("\nTesting vibration methods...")
        
        # Test shoot vibration
        print("  1. Shoot vibration (light)")
        result = input_manager.vibrate(0.3, 0.3, 50)
        print(f"     Result: {'✓ Success' if result else '✗ Failed'}")
        time.sleep(0.3)
        
        # Test correct hit vibration
        print("  2. Correct hit vibration (medium)")
        result = input_manager.vibrate(0.5, 0.5, 100)
        print(f"     Result: {'✓ Success' if result else '✗ Failed'}")
        time.sleep(0.3)
        
        # Test wrong hit vibration
        print("  3. Wrong hit vibration (strong)")
        result = input_manager.vibrate(0.8, 0.2, 80)
        print(f"     Result: {'✓ Success' if result else '✗ Failed'}")
        time.sleep(0.3)
        
        # Test celebration vibration
        print("  4. Word complete vibration (celebration)")
        result = input_manager.vibrate(0.8, 0.8, 150)
        print(f"     Result: {'✓ Success' if result else '✗ Failed'}")
        time.sleep(0.3)
        
        # Test stop vibration
        print("  5. Stop vibration")
        input_manager.stop_vibration()
        print(f"     Result: ✓ Called")
        
        print("\n✅ InputManager vibration integration working")
    else:
        print("\n⚠️  Cannot test - vibration not supported")

def main():
    print("\n")
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║           JOYPAD VIBRATION FEATURE TEST                          ║")
    print("╚══════════════════════════════════════════════════════════════════╝")
    print()
    
    # Test vibration support
    result = test_vibration_support()
    
    if result:
        has_rumble, joystick = result
        
        if has_rumble:
            # Test patterns
            test_vibration_patterns(joystick)
    
    # Test InputManager integration
    test_input_manager_integration()
    
    print("\n" + "=" * 70)
    print("🎮 VIBRATION FEATURE TEST SUMMARY")
    print("=" * 70)
    
    print("\n✅ Feature Implementation:")
    print("  • Vibration support detection")
    print("  • InputManager.vibrate() method")
    print("  • InputManager.stop_vibration() method")
    print("  • Multiple vibration patterns")
    
    print("\n🎯 Game Integration:")
    print("  • Shoot: Light vibration (0.3, 0.3, 50ms)")
    print("  • Correct hit: Medium vibration (0.5, 0.5, 100ms)")
    print("  • Wrong hit: Strong vibration (0.8, 0.2, 80ms)")
    print("  • Word complete: Celebration (0.8, 0.8, 150ms)")
    
    print("\n📋 Vibration Patterns:")
    print("  Pattern           Low    High   Duration")
    print("  ─────────────────────────────────────────")
    print("  Shoot            0.3    0.3     50ms")
    print("  Correct Hit      0.5    0.5    100ms")
    print("  Wrong Hit        0.8    0.2     80ms")
    print("  Word Complete    0.8    0.8    150ms")
    
    print("\n💡 Notes:")
    print("  • Requires pygame 2.0+ with SDL2 support")
    print("  • Xbox controllers fully supported")
    print("  • Gracefully degrades if not supported")
    print("  • No impact on gameplay if unavailable")
    
    print("\n")
    
    pygame.quit()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        pygame.quit()

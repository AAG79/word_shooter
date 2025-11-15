#!/usr/bin/env python3
"""
Quick start script for Word Shooter
"""

import subprocess
import sys

def main():
    print("🎯 Word Shooter - Starting Game...")
    print("=" * 40)
    
    try:
        subprocess.run([sys.executable, "main.py"])
    except KeyboardInterrupt:
        print("\n\nGame closed by user")
    except Exception as e:
        print(f"\nError running game: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

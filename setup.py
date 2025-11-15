#!/usr/bin/env python3
"""
Installation helper for Word Shooter
Checks and installs all required dependencies
"""

import subprocess
import sys

def check_package(package_name, import_name=None):
    """Check if a package is installed"""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        return True
    except ImportError:
        return False

def install_package(package_name):
    """Install a package using pip"""
    print(f"Installing {package_name}...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", 
            package_name, "--break-system-packages"
        ])
        return True
    except:
        return False

def main():
    print("🎯 Word Shooter - Dependency Checker")
    print("=" * 50)
    
    packages = [
        ("pygame", "pygame"),
        ("numpy", "numpy"),
        ("pyttsx3", "pyttsx3"),
        ("pytest", "pytest")
    ]
    
    missing = []
    
    # Check which packages are missing
    for pkg_name, import_name in packages:
        if check_package(pkg_name, import_name):
            print(f"✓ {pkg_name} is installed")
        else:
            print(f"✗ {pkg_name} is NOT installed")
            missing.append(pkg_name)
    
    print()
    
    # Install missing packages
    if missing:
        print(f"Found {len(missing)} missing package(s)")
        response = input("Install missing packages? (y/n): ")
        
        if response.lower() == 'y':
            for pkg in missing:
                if install_package(pkg):
                    print(f"✓ {pkg} installed successfully")
                else:
                    print(f"✗ Failed to install {pkg}")
        else:
            print("Skipping installation")
    else:
        print("✓ All dependencies are installed!")
    
    print()
    print("=" * 50)
    print("Setup complete! Run the game with: python3 main.py")

if __name__ == "__main__":
    main()

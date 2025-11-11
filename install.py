"""
SkyGuard AI - Automatic Installation Script
Installs all required libraries
"""

import subprocess
import sys

print("="*70)
print("🚁 SkyGuard AI - Installation Script")
print("="*70)
print()

print("This script will install all required Python libraries.")
print("This may take 10-20 minutes depending on your internet speed.\n")

response = input("Continue with installation? (y/n): ")
if response.lower() != 'y':
    print("Installation cancelled.")
    sys.exit(0)

print("\n" + "="*70)
print("📦 Installing packages...")
print("="*70 + "\n")

# List of packages to install
packages = [
    ('opencv-python', 'OpenCV (Computer Vision)'),
    ('numpy', 'NumPy (Numerical Computing)'),
    ('torch', 'PyTorch (Deep Learning)'),
    ('torchvision', 'TorchVision (Vision Utils)'),
    ('ultralytics', 'YOLO (Object Detection)'),
    ('matplotlib', 'Matplotlib (Plotting)'),
    ('pillow', 'Pillow (Image Processing)'),
    ('flask', 'Flask (Web Framework)'),
    ('flask-socketio', 'Flask-SocketIO (Real-time)'),
    ('pygame', 'Pygame (Simulation)'),
]

installed = []
failed = []

for i, (package, description) in enumerate(packages, 1):
    print(f"\n[{i}/{len(packages)}] Installing {description}...")
    print(f"Package: {package}")

    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install',
                              package, '--quiet'])
        print(f"✅ {package} installed successfully!")
        installed.append(package)

    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install {package}")
        print(f"Error: {e}")
        failed.append(package)

print("\n" + "="*70)
print("📊 INSTALLATION SUMMARY")
print("="*70)

print(f"\n✅ Successfully installed ({len(installed)}/{len(packages)}):")
for pkg in installed:
    print(f"  • {pkg}")

if failed:
    print(f"\n❌ Failed to install ({len(failed)}):")
    for pkg in failed:
        print(f"  • {pkg}")
    print("\n⚠️  Please install failed packages manually:")
    for pkg in failed:
        print(f"  pip install {pkg}")
else:
    print("\n🎉 All packages installed successfully!")

print("\n" + "="*70)
print("🧪 Running system test...")
print("="*70 + "\n")

# Run system test
try:
    subprocess.check_call([sys.executable, '5_Testing/system_test.py'])
except subprocess.CalledProcessError:
    print("\n⚠️  Some tests failed. Please check the output above.")
except FileNotFoundError:
    print("\n⚠️  System test script not found. Skipping test.")

print("\n" + "="*70)
print("✅ Installation complete!")
print("="*70)
print("\nNext steps:")
print("1. Run: python 1_AI_Development/scripts/first_test.py")
print("2. See README.md for full instructions")
print("="*70)

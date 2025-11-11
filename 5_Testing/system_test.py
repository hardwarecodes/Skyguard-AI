"""
SkyGuard AI - Complete System Test
Tests all components individually and together
"""

import cv2
import sys
from datetime import datetime

print("="*70)
print("🧪 SkyGuard AI - System Test Suite")
print("="*70)
print()

# Test results
test_results = []

def test_result(name, passed, message=""):
    """Record test result"""
    status = "✅ PASS" if passed else "❌ FAIL"
    result = f"{status} - {name}"
    if message:
        result += f": {message}"
    print(result)
    test_results.append((name, passed, message))
    return passed

print("🔍 Starting component tests...\n")

# TEST 1: Python Version
print("TEST 1: Python Version Check")
import sys
version = sys.version_info
passed = version.major == 3 and version.minor >= 8
test_result("Python Version", passed,
            f"v{version.major}.{version.minor}.{version.micro}")
print()

# TEST 2: Required Libraries
print("TEST 2: Required Libraries")

libraries = {
    'cv2': 'OpenCV',
    'numpy': 'NumPy',
    'torch': 'PyTorch',
    'PIL': 'Pillow',
}

for module_name, display_name in libraries.items():
    try:
        if module_name == 'PIL':
            from PIL import Image
            version = Image.__version__ if hasattr(Image, '__version__') else "installed"
        else:
            module = __import__(module_name)
            version = module.__version__ if hasattr(module, '__version__') else "installed"

        test_result(f"{display_name} Import", True, f"v{version}")
    except ImportError as e:
        test_result(f"{display_name} Import", False, str(e))

print()

# TEST 3: YOLO Model
print("TEST 3: YOLO AI Model")
try:
    from ultralytics import YOLO
    model = YOLO('yolov8n.pt')
    test_result("YOLO Model Load", True, "yolov8n.pt loaded")

    # Test prediction on blank image
    import numpy as np
    test_img = np.zeros((640, 640, 3), dtype=np.uint8)
    results = model(test_img, verbose=False)
    test_result("YOLO Inference", True, "Prediction successful")

except Exception as e:
    test_result("YOLO Model Load", False, str(e))

print()

# TEST 4: Camera
print("TEST 4: Camera Hardware")
cap = cv2.VideoCapture(0)

if cap.isOpened():
    ret, frame = cap.read()
    if ret:
        height, width = frame.shape[:2]
        test_result("Camera Access", True, f"{width}x{height}")

        # Save test image
        cv2.imwrite('test_camera_capture.jpg', frame)
        test_result("Camera Image Capture", True, "Image saved")
    else:
        test_result("Camera Frame Read", False, "Cannot read frame")

    cap.release()
else:
    test_result("Camera Access", False, "Cannot open camera")

print()

# TEST 5: Flask (Web Dashboard)
print("TEST 5: Web Dashboard Dependencies")
try:
    import flask
    test_result("Flask Import", True, f"v{flask.__version__}")

    import flask_socketio
    test_result("Flask-SocketIO Import", True, "installed")
except ImportError as e:
    test_result("Web Dependencies", False, str(e))

print()

# TEST 6: Pygame (Simulator)
print("TEST 6: Simulator Dependencies")
try:
    import pygame
    pygame.init()
    test_result("Pygame Import", True, f"v{pygame.version.ver}")
    pygame.quit()
except ImportError as e:
    test_result("Pygame Import", False, str(e))

print()

# TEST 7: Detection Performance
print("TEST 7: AI Detection Performance")
try:
    from ultralytics import YOLO
    import time
    import numpy as np

    model = YOLO('yolov8n.pt')

    # Generate test images
    test_times = []
    for i in range(5):
        test_img = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)

        start = time.time()
        results = model(test_img, verbose=False)
        end = time.time()

        test_times.append(end - start)

    avg_time = sum(test_times) / len(test_times)
    fps = 1.0 / avg_time

    passed = avg_time < 0.2  # Should be under 200ms
    test_result("Detection Speed", passed,
                f"{avg_time*1000:.1f}ms avg ({fps:.1f} FPS)")

except Exception as e:
    test_result("Detection Performance", False, str(e))

print()

# TEST 8: File System
print("TEST 8: File System & Folders")
import os

folders = [
    '1_AI_Development/scripts',
    '1_AI_Development/models',
    '2_Hardware',
    '3_Flight_Software',
    '4_Communication/ground_station_web',
    '5_Testing',
    '6_Documentation',
    '7_Presentation',
    'simulation'
]

base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for folder in folders:
    full_path = os.path.join(base_path, folder)
    exists = os.path.exists(full_path)
    test_result(f"Folder: {folder}", exists)

print()

# TEST 9: Script Files
print("TEST 9: Script Files")

scripts = [
    '1_AI_Development/scripts/first_test.py',
    '1_AI_Development/scripts/person_counter.py',
    '1_AI_Development/scripts/safety_gear_detector.py',
    '1_AI_Development/scripts/zone_monitor.py',
    'simulation/drone_simulator.py',
    '4_Communication/ground_station_web/app.py',
]

for script in scripts:
    full_path = os.path.join(base_path, script)
    exists = os.path.exists(full_path)
    test_result(f"Script: {script}", exists)

print()

# SUMMARY
print("\n" + "="*70)
print("📊 TEST SUMMARY")
print("="*70)

total_tests = len(test_results)
passed_tests = sum(1 for _, passed, _ in test_results if passed)
failed_tests = total_tests - passed_tests

print(f"Total Tests: {total_tests}")
print(f"✅ Passed: {passed_tests}")
print(f"❌ Failed: {failed_tests}")
print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")

print("\n" + "="*70)

if failed_tests == 0:
    print("🎉 ALL TESTS PASSED! System is ready!")
    print("="*70)
    sys.exit(0)
else:
    print("⚠️  SOME TESTS FAILED! Please fix issues before proceeding.")
    print("\nFailed Tests:")
    for name, passed, message in test_results:
        if not passed:
            print(f"  ❌ {name}: {message}")
    print("="*70)
    sys.exit(1)

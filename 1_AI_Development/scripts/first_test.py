"""
SkyGuard AI - First AI Detection Test
Your first working AI detector!

यह code आपके webcam से लोगों को detect करेगा
"""

from ultralytics import YOLO
import cv2
import sys

print("="*60)
print("🚁 SkyGuard AI - First Detection Test")
print("="*60)

print("\n📥 Loading AI model... (first time = download ~6MB)")
try:
    model = YOLO('yolov8n.pt')
    print("✅ Model loaded successfully!\n")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    print("Make sure you have internet connection for first download")
    sys.exit(1)

print("📷 Opening webcam...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Error: Could not open webcam")
    print("\nTroubleshooting:")
    print("1. Check if webcam is connected")
    print("2. Close other apps using webcam (Zoom, Teams, etc.)")
    print("3. Try changing camera index: cv2.VideoCapture(1)")
    sys.exit(1)

print("✅ Webcam opened successfully!")
print("\n" + "="*60)
print("🎥 DETECTION STARTED!")
print("="*60)
print("Controls:")
print("  - Press 'q' to QUIT")
print("  - Press 's' to SAVE screenshot")
print("="*60)
print()

frame_count = 0
detection_count = 0

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Error reading frame")
            break

        frame_count += 1

        # Run AI detection
        results = model(frame, verbose=False)

        # Draw boxes on detected objects
        annotated_frame = results[0].plot()

        # Show frame
        cv2.imshow('SkyGuard AI - First Detection Test (Press Q to quit)',
                   annotated_frame)

        # Print detections (only if confidence > 50%)
        for r in results:
            for box in r.boxes:
                class_name = model.names[int(box.cls[0])]
                confidence = float(box.conf[0])

                if confidence > 0.5:
                    detection_count += 1
                    print(f"✅ Frame {frame_count}: Detected {class_name} "
                          f"({confidence*100:.0f}% confidence)")

        # Check keyboard
        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            print("\n⚠️ Quitting...")
            break
        elif key == ord('s'):
            filename = f"detection_screenshot_{frame_count}.jpg"
            cv2.imwrite(filename, annotated_frame)
            print(f"📸 Screenshot saved: {filename}")

except KeyboardInterrupt:
    print("\n⚠️ Stopped by user (Ctrl+C)")

except Exception as e:
    print(f"\n❌ Error: {e}")

finally:
    cap.release()
    cv2.destroyAllWindows()

    print("\n" + "="*60)
    print("✅ TEST COMPLETED!")
    print("="*60)
    print(f"Total frames processed: {frame_count}")
    print(f"Total detections made: {detection_count}")
    print("\n🎉 Congratulations! Your first AI detector works!")
    print("="*60)

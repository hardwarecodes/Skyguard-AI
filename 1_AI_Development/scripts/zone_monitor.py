"""
SkyGuard AI - Restricted Zone Monitor
Detects when people enter restricted areas
Uses virtual boundary detection
"""

from ultralytics import YOLO
import cv2
import numpy as np
from datetime import datetime

print("🚁 SkyGuard AI - Zone Monitor")
print("="*60)

# Load model
model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)

# Get frame dimensions
ret, test_frame = cap.read()
if not ret:
    print("❌ Cannot read from camera")
    exit()

height, width = test_frame.shape[:2]

# Define restricted zone (center rectangle)
# Format: (x1, y1, x2, y2)
zone_x1 = int(width * 0.3)
zone_y1 = int(height * 0.3)
zone_x2 = int(width * 0.7)
zone_y2 = int(height * 0.7)

restricted_zone = (zone_x1, zone_y1, zone_x2, zone_y2)

print(f"✅ Restricted zone set: {restricted_zone}")
print("🔴 Red box = Restricted Area")
print("Press 'q' to quit\n")

intrusion_count = 0
frame_count = 0

def point_in_zone(point, zone):
    """Check if point is inside zone"""
    x, y = point
    x1, y1, x2, y2 = zone
    return x1 <= x <= x2 and y1 <= y <= y2

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # Run detection
        results = model(frame, verbose=False)

        # Draw restricted zone
        cv2.rectangle(frame, (zone_x1, zone_y1), (zone_x2, zone_y2),
                     (0, 0, 255), 3)

        # Add zone label
        cv2.putText(frame, 'RESTRICTED ZONE', (zone_x1, zone_y1 - 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Check for intrusions
        intrusion_detected = False

        for r in results:
            for box in r.boxes:
                class_name = model.names[int(box.cls[0])]
                confidence = float(box.conf[0])

                if class_name == 'person' and confidence > 0.6:
                    # Get bounding box center
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    center_x = int((x1 + x2) / 2)
                    center_y = int((y1 + y2) / 2)

                    # Check if person is in restricted zone
                    if point_in_zone((center_x, center_y), restricted_zone):
                        intrusion_detected = True
                        intrusion_count += 1

                        # Draw special alert box
                        cv2.rectangle(frame, (int(x1), int(y1)),
                                    (int(x2), int(y2)), (0, 0, 255), 3)

                        # Add alert text
                        cv2.putText(frame, 'INTRUSION!',
                                  (int(x1), int(y1) - 10),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.9,
                                  (0, 0, 255), 2)

                        timestamp = datetime.now().strftime("%H:%M:%S")
                        print(f"🚨 [{timestamp}] INTRUSION DETECTED! "
                              f"Person at ({center_x}, {center_y})")

        # Status overlay
        if intrusion_detected:
            status_text = 'STATUS: INTRUSION ALERT!'
            status_color = (0, 0, 255)
        else:
            status_text = 'STATUS: Zone Secure'
            status_color = (0, 255, 0)

        cv2.putText(frame, status_text, (10, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, status_color, 2)

        # Intrusion counter
        counter_text = f'Total Intrusions: {intrusion_count}'
        cv2.putText(frame, counter_text, (10, 100),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

        cv2.imshow('SkyGuard AI - Zone Monitor', frame)

        # Quit on 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except KeyboardInterrupt:
    print("\n⚠️  Monitoring stopped")

finally:
    cap.release()
    cv2.destroyAllWindows()

    print("\n" + "="*60)
    print("📊 ZONE MONITORING REPORT")
    print("="*60)
    print(f"Frames processed: {frame_count}")
    print(f"Intrusions detected: {intrusion_count}")

    if frame_count > 0:
        intrusion_rate = (intrusion_count / frame_count) * 100
        print(f"Intrusion rate: {intrusion_rate:.2f}%")

    print("="*60)

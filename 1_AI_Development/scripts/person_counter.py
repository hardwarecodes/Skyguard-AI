"""
SkyGuard AI - Person Counter
Counts how many people are in frame
Useful for crowd monitoring at construction sites
"""

from ultralytics import YOLO
import cv2
from datetime import datetime

print("🚁 SkyGuard AI - Person Counter")
print("="*60)

# Load model
model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)

# Settings
MAX_PEOPLE_ALERT = 3  # Alert if more than 3 people

# Statistics
total_frames = 0
max_people_seen = 0
alert_count = 0

print("✅ System ready!")
print(f"⚠️  Alert threshold: {MAX_PEOPLE_ALERT} people")
print("Press 'q' to quit, 'r' to reset counter\n")

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        total_frames += 1

        # Run detection
        results = model(frame, verbose=False)

        # Count persons
        person_count = 0
        for r in results:
            for box in r.boxes:
                class_name = model.names[int(box.cls[0])]
                if class_name == 'person':
                    person_count += 1

        # Update statistics
        if person_count > max_people_seen:
            max_people_seen = person_count

        # Draw results
        annotated_frame = results[0].plot()

        # Add counter display
        counter_text = f'People Count: {person_count}'
        cv2.putText(annotated_frame, counter_text, (10, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)

        # Add max counter
        max_text = f'Max Seen: {max_people_seen}'
        cv2.putText(annotated_frame, max_text, (10, 100),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

        # Check for alert condition
        if person_count > MAX_PEOPLE_ALERT:
            alert_count += 1
            alert_text = 'ALERT: Too Many People!'
            cv2.putText(annotated_frame, alert_text, (10, 150),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"🚨 [{timestamp}] ALERT! {person_count} people detected "
                  f"(threshold: {MAX_PEOPLE_ALERT})")

        cv2.imshow('SkyGuard AI - Person Counter', annotated_frame)

        # Keyboard controls
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('r'):
            max_people_seen = 0
            alert_count = 0
            print("📊 Statistics reset!")

except KeyboardInterrupt:
    print("\n⚠️  Stopped by user")

finally:
    cap.release()
    cv2.destroyAllWindows()

    print("\n" + "="*60)
    print("📊 SESSION STATISTICS")
    print("="*60)
    print(f"Total frames processed: {total_frames}")
    print(f"Maximum people seen: {max_people_seen}")
    print(f"Total alerts triggered: {alert_count}")
    print("="*60)

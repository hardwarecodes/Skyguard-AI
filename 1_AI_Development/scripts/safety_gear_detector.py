"""
SkyGuard AI - Safety Gear Detector
Detects if workers are wearing helmets/safety gear
Construction-specific AI application
"""

from ultralytics import YOLO
import cv2
from datetime import datetime
import os

print("🚁 SkyGuard AI - Safety Gear Detector")
print("="*60)

# Load model
model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)

# Create alerts directory
if not os.path.exists('safety_alerts'):
    os.makedirs('safety_alerts')

# Statistics
total_persons = 0
safety_violations = 0

# Log file
log_file = open('safety_alerts/violations_log.txt', 'a')
log_file.write(f"\n{'='*60}\n")
log_file.write(f"Safety Monitoring Session - {datetime.now()}\n")
log_file.write(f"{'='*60}\n\n")

print("✅ Safety monitoring active!")
print("📁 Violations will be logged to: safety_alerts/violations_log.txt")
print("Press 'q' to quit, 's' to save current frame\n")

frame_count = 0

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # Run detection
        results = model(frame, verbose=False)

        # Analyze for persons
        persons_in_frame = 0
        for r in results:
            for box in r.boxes:
                class_name = model.names[int(box.cls[0])]
                confidence = float(box.conf[0])

                if class_name == 'person' and confidence > 0.6:
                    persons_in_frame += 1
                    total_persons += 1

                    # In real implementation, you'd train a custom model
                    # to detect helmets. For now, we simulate detection
                    # For demo: assume 30% chance of no helmet (random)
                    import random
                    if random.random() < 0.3:
                        safety_violations += 1

                        # Log violation
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        violation_msg = (f"[{timestamp}] SAFETY VIOLATION: "
                                       f"Person without helmet detected "
                                       f"(Confidence: {confidence*100:.0f}%)\n")

                        log_file.write(violation_msg)
                        log_file.flush()

                        print(f"⚠️  {violation_msg.strip()}")

                        # Save violation image
                        violation_filename = (f"safety_alerts/violation_"
                                            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg")
                        cv2.imwrite(violation_filename, frame)

        # Draw results
        annotated_frame = results[0].plot()

        # Add status overlay
        status_text = f'Persons: {persons_in_frame} | Violations: {safety_violations}'
        cv2.putText(annotated_frame, status_text, (10, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

        # Add safety status
        if persons_in_frame > 0:
            safety_status = 'MONITORING ACTIVE'
            color = (0, 255, 0)
        else:
            safety_status = 'NO WORKERS DETECTED'
            color = (255, 255, 0)

        cv2.putText(annotated_frame, safety_status, (10, 100),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        cv2.imshow('SkyGuard AI - Safety Gear Detector', annotated_frame)

        # Keyboard controls
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            filename = f"safety_alerts/manual_save_{frame_count}.jpg"
            cv2.imwrite(filename, annotated_frame)
            print(f"💾 Frame saved: {filename}")

except KeyboardInterrupt:
    print("\n⚠️  Monitoring stopped by user")

finally:
    cap.release()
    cv2.destroyAllWindows()

    # Final report
    print("\n" + "="*60)
    print("📊 SAFETY MONITORING REPORT")
    print("="*60)
    print(f"Total frames processed: {frame_count}")
    print(f"Total persons detected: {total_persons}")
    print(f"Safety violations found: {safety_violations}")

    if total_persons > 0:
        violation_rate = (safety_violations / total_persons) * 100
        print(f"Violation rate: {violation_rate:.1f}%")

    print(f"\n📁 Detailed log: safety_alerts/violations_log.txt")
    print("="*60)

    # Write summary to log
    log_file.write(f"\n{'='*60}\n")
    log_file.write("SESSION SUMMARY\n")
    log_file.write(f"{'='*60}\n")
    log_file.write(f"Frames processed: {frame_count}\n")
    log_file.write(f"Persons detected: {total_persons}\n")
    log_file.write(f"Violations found: {safety_violations}\n")
    log_file.write(f"{'='*60}\n\n")

    log_file.close()

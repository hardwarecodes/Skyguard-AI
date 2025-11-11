"""
SkyGuard AI - Web-Based Ground Station
Real-time drone monitoring and control dashboard
Run: python app.py
Access: http://localhost:5000
"""

from flask import Flask, render_template, Response, jsonify
from flask_socketio import SocketIO, emit
import cv2
from ultralytics import YOLO
import json
from datetime import datetime
import threading
import time
import numpy as np

app = Flask(__name__)
app.config['SECRET_KEY'] = 'skyguard_ai_secret_2024'
socketio = SocketIO(app, cors_allowed_origins="*")

# Global variables
camera = None
detection_active = False
model = None

drone_status = {
    'battery': 100.0,
    'altitude': 0.0,
    'speed': 0.0,
    'latitude': 28.6139,  # New Delhi coordinates (example)
    'longitude': 77.2090,
    'status': 'IDLE',
    'mode': 'MANUAL',
    'armed': False,
    'satellites': 0,
    'signal_strength': 100
}

alert_history = []
detection_stats = {
    'total_detections': 0,
    'persons': 0,
    'vehicles': 0,
    'others': 0
}

def initialize_ai():
    """Initialize AI model"""
    global model
    try:
        print("🤖 Loading AI model...")
        model = YOLO('yolov8n.pt')
        print("✅ AI model loaded successfully")
        return True
    except Exception as e:
        print(f"❌ Error loading AI model: {e}")
        return False

def generate_frames():
    """Video streaming generator function"""
    global camera, detection_active, model

    try:
        camera = cv2.VideoCapture(0)

        if not camera.isOpened():
            print("❌ Cannot open camera")
            return

        print("📹 Camera opened successfully")

        while True:
            success, frame = camera.read()
            if not success:
                print("⚠️  Failed to read frame")
                break

            if detection_active and model is not None:
                try:
                    # Run AI detection
                    results = model(frame, verbose=False)
                    annotated_frame = results[0].plot()

                    # Process detections
                    for r in results:
                        for box in r.boxes:
                            class_name = model.names[int(box.cls[0])]
                            confidence = float(box.conf[0])

                            if confidence > 0.6:
                                # Update statistics
                                detection_stats['total_detections'] += 1

                                if class_name == 'person':
                                    detection_stats['persons'] += 1
                                elif class_name in ['car', 'truck', 'bus', 'motorcycle']:
                                    detection_stats['vehicles'] += 1
                                else:
                                    detection_stats['others'] += 1

                                # Create alert
                                alert = {
                                    'timestamp': datetime.now().strftime('%H:%M:%S'),
                                    'date': datetime.now().strftime('%Y-%m-%d'),
                                    'type': class_name.upper(),
                                    'confidence': f"{confidence*100:.0f}%",
                                    'location': f"({drone_status['latitude']:.4f}, {drone_status['longitude']:.4f})",
                                    'threat_level': 'HIGH' if class_name == 'person' else 'MEDIUM'
                                }

                                # Avoid duplicate alerts (same type within 2 seconds)
                                if not alert_history or \
                                   alert_history[-1]['type'] != alert['type'] or \
                                   alert_history[-1]['timestamp'] != alert['timestamp']:
                                    alert_history.append(alert)
                                    socketio.emit('new_alert', alert)

                                    print(f"🚨 Alert: {class_name} detected ({confidence*100:.0f}%)")

                    frame = annotated_frame

                except Exception as e:
                    print(f"❌ Detection error: {e}")

            else:
                # Add "AI OFF" indicator
                cv2.putText(frame, 'AI Detection: OFF', (10, 30),
                          cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            # Encode frame
            ret, buffer = cv2.imencode('.jpg', frame,
                                      [cv2.IMWRITE_JPEG_QUALITY, 85])

            if not ret:
                continue

            frame_bytes = buffer.tobytes()

            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

    except Exception as e:
        print(f"❌ Streaming error: {e}")

    finally:
        if camera:
            camera.release()
            print("📹 Camera released")

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    """Video streaming route"""
    return Response(generate_frames(),
                   mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/api/stats')
def get_stats():
    """Get detection statistics"""
    return jsonify(detection_stats)

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    print('✅ Client connected')
    emit('status_update', drone_status)
    emit('stats_update', detection_stats)

    # Send recent alerts
    if alert_history:
        for alert in alert_history[-10:]:
            emit('new_alert', alert)

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print('⚠️  Client disconnected')

@socketio.on('start_detection')
def handle_start_detection():
    """Start AI detection"""
    global detection_active

    if model is None:
        if not initialize_ai():
            emit('error', {'message': 'Failed to load AI model'})
            return

    detection_active = True
    emit('message', {'text': '🤖 AI Detection Started', 'type': 'success'})
    print("🤖 AI detection started")

@socketio.on('stop_detection')
def handle_stop_detection():
    """Stop AI detection"""
    global detection_active
    detection_active = False
    emit('message', {'text': '⏸️ AI Detection Stopped', 'type': 'info'})
    print("⏸️  AI detection stopped")

@socketio.on('drone_command')
def handle_drone_command(data):
    """Handle drone control commands"""
    command = data.get('cmd', '')
    print(f"📡 Received command: {command}")

    if command == 'arm':
        drone_status['armed'] = True
        drone_status['status'] = 'ARMED'
        emit('message', {'text': '✅ Drone Armed', 'type': 'success'})

    elif command == 'disarm':
        drone_status['armed'] = False
        drone_status['status'] = 'DISARMED'
        emit('message', {'text': '⏸️ Drone Disarmed', 'type': 'info'})

    elif command == 'takeoff':
        if drone_status['armed']:
            drone_status['status'] = 'TAKING OFF'
            drone_status['mode'] = 'AUTO'
            emit('message', {'text': '🛫 Taking Off...', 'type': 'warning'})
        else:
            emit('message', {'text': '❌ Arm drone first!', 'type': 'error'})

    elif command == 'land':
        drone_status['status'] = 'LANDING'
        emit('message', {'text': '🛬 Landing...', 'type': 'warning'})

    elif command == 'rtl':
        drone_status['status'] = 'RETURNING HOME'
        drone_status['mode'] = 'RTL'
        emit('message', {'text': '🏠 Returning to Launch', 'type': 'warning'})

    elif command == 'patrol':
        drone_status['status'] = 'PATROLLING'
        drone_status['mode'] = 'AUTO'
        emit('message', {'text': '🔄 Starting Patrol', 'type': 'info'})

    socketio.emit('status_update', drone_status)

@socketio.on('request_status')
def handle_status_request():
    """Send current status"""
    emit('status_update', drone_status)
    emit('stats_update', detection_stats)

def simulate_drone_telemetry():
    """Simulate drone status updates"""
    global drone_status

    while True:
        try:
            if drone_status['status'] in ['FLYING', 'PATROLLING', 'INVESTIGATING']:
                # Simulate flight parameters
                drone_status['battery'] -= 0.05
                drone_status['altitude'] = 15.0 + np.sin(time.time()) * 2
                drone_status['speed'] = 5.0 + np.random.uniform(-0.5, 0.5)
                drone_status['latitude'] += 0.00001 * np.random.uniform(-1, 1)
                drone_status['longitude'] += 0.00001 * np.random.uniform(-1, 1)
                drone_status['satellites'] = np.random.randint(10, 16)

                if drone_status['battery'] < 0:
                    drone_status['battery'] = 0
                    drone_status['status'] = 'BATTERY DEPLETED'

                elif drone_status['battery'] < 20:
                    drone_status['status'] = 'LOW BATTERY'

            elif drone_status['status'] == 'TAKING OFF':
                drone_status['altitude'] += 0.5
                if drone_status['altitude'] >= 15:
                    drone_status['status'] = 'FLYING'

            elif drone_status['status'] == 'LANDING':
                drone_status['altitude'] -= 0.5
                if drone_status['altitude'] <= 0:
                    drone_status['altitude'] = 0
                    drone_status['status'] = 'LANDED'
                    drone_status['armed'] = False

            # Broadcast status
            socketio.emit('status_update', drone_status)
            socketio.emit('stats_update', detection_stats)

        except Exception as e:
            print(f"❌ Telemetry error: {e}")

        time.sleep(1)  # Update every second

if __name__ == '__main__':
    print("="*60)
    print("🚁 SkyGuard AI - Ground Station")
    print("="*60)

    # Initialize AI model
    initialize_ai()

    # Start telemetry simulation thread
    telemetry_thread = threading.Thread(target=simulate_drone_telemetry, daemon=True)
    telemetry_thread.start()
    print("📡 Telemetry simulation started")

    print("\n🌐 Starting web server...")
    print("📱 Access dashboard at: http://localhost:5000")
    print("="*60)
    print("\n💡 Press Ctrl+C to stop\n")

    try:
        socketio.run(app, debug=False, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\n⚠️  Server stopped by user")
        if camera:
            camera.release()

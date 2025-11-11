# 🤖 AI Development Folder

This folder contains all AI/ML related code and resources.

## 📁 Structure

```
1_AI_Development/
├── scripts/           # Python scripts (READY TO RUN!)
│   ├── first_test.py              # Basic AI detection
│   ├── person_counter.py          # Count people
│   ├── safety_gear_detector.py    # Helmet detection
│   └── zone_monitor.py            # Restricted zone monitoring
├── models/            # Trained AI models (auto-downloaded)
├── datasets/          # Training data (add your own)
├── training_data/     # Custom dataset for training
└── test_videos/       # Test footage for validation
```

## 🚀 Quick Start

### Run Your First AI Detection:

```bash
cd "D:\skyguard AI\1_AI_Development\scripts"
python first_test.py
```

**What it does:**
- Opens your webcam
- Detects objects in real-time
- Shows bounding boxes
- Prints confidence scores

**Controls:**
- Press `Q` to quit
- Press `S` to save screenshot

---

## 📜 Available Scripts

### 1. first_test.py
**Purpose:** Basic AI object detection
**Use Case:** Learn how YOLO detection works
**Run:** `python first_test.py`

### 2. person_counter.py
**Purpose:** Counts people in frame
**Use Case:** Crowd monitoring, security
**Features:**
- Real-time person counting
- Alert when count > threshold
- Statistics tracking

**Run:** `python person_counter.py`

### 3. safety_gear_detector.py
**Purpose:** Construction safety monitoring
**Use Case:** Detect missing helmets/safety gear
**Features:**
- Logs violations to file
- Saves violation images
- Generates reports

**Run:** `python safety_gear_detector.py`

### 4. zone_monitor.py
**Purpose:** Restricted area monitoring
**Use Case:** Detect unauthorized entry
**Features:**
- Virtual boundary detection
- Intrusion alerts
- Path tracking

**Run:** `python zone_monitor.py`

---

## 🎓 How YOLO Works

**YOLO (You Only Look Once)** is a real-time object detection AI.

### What it can detect (80 classes):
- **People:** person
- **Vehicles:** car, truck, bus, motorcycle, bicycle
- **Animals:** dog, cat, bird, horse, cow
- **Objects:** backpack, umbrella, bottle, chair, etc.

### How to use in your code:

```python
from ultralytics import YOLO

# Load model
model = YOLO('yolov8n.pt')  # 'n' = nano (fastest)

# Run detection
results = model(image)

# Get detections
for r in results:
    for box in r.boxes:
        class_name = model.names[int(box.cls[0])]
        confidence = float(box.conf[0])
        print(f"Detected: {class_name} ({confidence*100:.0f}%)")
```

---

## 🔧 Customization

### Change Detection Confidence:

```python
# In any script, find this line:
if confidence > 0.6:  # 60% confidence

# Change to:
if confidence > 0.8:  # 80% confidence (fewer false positives)
# OR
if confidence > 0.4:  # 40% confidence (more detections)
```

### Detect Specific Objects Only:

```python
# Only detect persons
if class_name == 'person':
    # Your code here

# Only detect vehicles
if class_name in ['car', 'truck', 'bus']:
    # Your code here
```

### Save Detections to File:

```python
# Add after detection:
with open('detections.txt', 'a') as f:
    f.write(f"{timestamp}: {class_name} detected\n")
```

---

## 📊 Training Custom Model (Advanced)

**To detect construction-specific objects (helmets, safety vests, etc.):**

### Step 1: Collect Images
- Take 200-500 photos
- Include: workers with/without helmets, safety gear, equipment
- Variety: different angles, lighting, backgrounds

### Step 2: Label Images
- Use Roboflow.com (free)
- Draw boxes around objects
- Label: "helmet", "no_helmet", "vest", "no_vest"
- Export in YOLO format

### Step 3: Train on Google Colab
```python
# In Google Colab notebook:
!pip install ultralytics

from ultralytics import YOLO

# Load pre-trained model
model = YOLO('yolov8n.pt')

# Train on your data
results = model.train(
    data='path/to/data.yaml',
    epochs=50,
    imgsz=640
)

# Save trained model
model.save('custom_model.pt')
```

### Step 4: Use Custom Model
```python
# In your script:
model = YOLO('custom_model.pt')  # Your trained model
```

**Training time:** 1-2 hours on Colab GPU (free!)

---

## 🐛 Troubleshooting

### Model not downloading:
```bash
# Manually download:
# Go to: https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
# Place in: 1_AI_Development/models/
```

### Camera not working:
```python
# Try different camera index:
cap = cv2.VideoCapture(0)  # Default
# OR
cap = cv2.VideoCapture(1)  # External camera
```

### Low FPS (slow detection):
```python
# Use smaller image size:
results = model(frame, imgsz=320)  # Faster but less accurate
# OR use Nano model (already default)
```

### False detections:
```python
# Increase confidence threshold:
if confidence > 0.8:  # Higher = fewer false positives
```

---

## 📈 Performance Benchmarks

**On typical laptop (no GPU):**
- **YOLOv8n**: 5-10 FPS (FAST)
- **YOLOv8s**: 2-5 FPS (BALANCED)
- **YOLOv8m**: 1-2 FPS (ACCURATE but slow)

**On Jetson Nano (GPU):**
- **YOLOv8n**: 15-20 FPS ✅ RECOMMENDED
- **YOLOv8s**: 8-12 FPS
- **YOLOv8m**: 4-6 FPS

**On Raspberry Pi 4:**
- **YOLOv8n**: 3-6 FPS (Acceptable)
- **YOLOv8s**: 1-2 FPS (Too slow)

---

## 💡 Tips for Competition Demo

### Make it Impressive:

1. **Live Detection:**
   - Use `first_test.py` or `person_counter.py`
   - Walk in front of camera
   - Show real-time detection

2. **Construction Scenario:**
   - Use `safety_gear_detector.py`
   - Wear helmet, take it off
   - Show violation detection

3. **Security Demo:**
   - Use `zone_monitor.py`
   - Draw restricted area on screen
   - Walk into zone, show alert

4. **Explain While Demoing:**
   - "AI runs on device, no cloud needed"
   - "Detects in under 100ms"
   - "Can identify 80 different objects"
   - "Construction-specific training possible"

---

## 📚 Next Steps

After mastering these scripts:

1. **Modify Scripts:**
   - Add new features
   - Change detection logic
   - Improve alerting

2. **Create Custom Model:**
   - Follow training guide above
   - Detect construction-specific items

3. **Integrate with Drone:**
   - See `3_Flight_Software` folder
   - Connect to camera on drone
   - Test in flight

4. **Build Web Interface:**
   - See `4_Communication` folder
   - Show detections on dashboard

---

## ✅ Checklist

Before moving to next phase:

- [ ] All scripts run successfully
- [ ] Understand how YOLO detection works
- [ ] Can modify confidence thresholds
- [ ] Tested with different objects
- [ ] Understand performance trade-offs
- [ ] (Optional) Trained custom model

---

**You're ready to build amazing AI-powered applications! 🚀**

Questions? Check main README.md or documentation files.

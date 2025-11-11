# SkyGuard AI - Optimized Bill of Materials (₹50,000 Budget)
## Modified for Solo Developer & Budget Constraints

---

## 💰 COST-OPTIMIZED COMPONENT LIST

### Core Flight System (₹18,500)

| Component | Model | Purpose | Source | Cost (₹) |
|-----------|-------|---------|--------|----------|
| **Drone Frame** | F450 Quadcopter Kit | Structure + motors + ESCs | Amazon/Robu.in | 5,500 |
| **Flight Controller** | APM 2.8 (budget alternative) | Flight control | Robu.in | 3,500 |
| **Battery** | 3S 2200mAh LiPo (2x) | Power | Amazon | 3,000 |
| **Propellers** | 10x4.5 (12pcs) | Thrust + spares | Amazon | 500 |
| **GPS Module** | Neo-M8N | Navigation | Robu.in | 1,800 |
| **Power Module** | XT60 with sensor | Power distribution | Robu.in | 800 |
| **Battery Charger** | B6 Balance Charger | Charging | Amazon | 2,400 |
| **Transmitter/Receiver** | FlySky FS-i6 (6ch) | Manual control | Amazon | 3,000 |

**Subtotal:** ₹18,500

---

### AI Processing System (₹17,500)

| Component | Model | Purpose | Source | Cost (₹) |
|-----------|-------|---------|--------|----------|
| **AI Computer - OPTION 1** | Raspberry Pi 4 (8GB) | Edge AI (slower but works) | Amazon/Robocraze | 8,500 |
| **AI Computer - OPTION 2** | NVIDIA Jetson Nano 4GB | Edge AI (faster, recommended) | Amazon | 12,000 |
| **Camera** | Raspberry Pi Camera v2 | Video capture | Robu.in | 2,500 |
| **Camera Mount** | 2-axis servo gimbal | Stabilization | Amazon | 1,500 |
| **SD Card** | 128GB Class 10 | Storage | Amazon | 1,200 |
| **Cooling** | Small 5V fan + heatsink | Keep AI cool | Local electronics | 300 |
| **USB Powerbank** | 10000mAh | Power for AI board | Amazon | 800 |

**Option 1 Total (with Pi 4):** ₹14,800
**Option 2 Total (with Jetson Nano):** ₹18,300

---

### Communication & Sensors (₹3,500)

| Component | Model | Purpose | Source | Cost (₹) |
|-----------|-------|---------|--------|----------|
| **LoRa Module** | SX1278 433MHz (2x) | Long-range alerts | Robu.in | 1,800 |
| **Ultrasonic Sensor** | HC-SR04 (4x) | Basic obstacle detection | Local | 400 |
| **Voltage Sensor** | Voltage divider module | Battery monitor | Robu.in | 200 |
| **Buzzer** | Active buzzer 5V | Audio alerts | Local | 100 |
| **LED Strip** | WS2812B (1m) | Status indicators | Amazon | 300 |
| **Wires & Connectors** | Jumper wires, JST, Dupont | Connections | Local | 700 |

**Subtotal:** ₹3,500

---

### Miscellaneous (₹3,000)

| Component | Purpose | Cost (₹) |
|-----------|---------|----------|
| 3D printed mounts | Camera, Pi/Jetson mounting | 1,000 |
| Velcro straps | Battery securing | 200 |
| Soldering supplies | Iron, solder, flux | 800 |
| Screws, nuts, bolts | Assembly | 300 |
| Cable ties, heat shrink | Wire management | 200 |
| Anti-vibration pads | Camera stability | 300 |
| Spare parts buffer | Extra props, wires | 200 |

**Subtotal:** ₹3,000

---

## 📊 TOTAL COST BREAKDOWN

**OPTION A: Raspberry Pi 4 Based (Entry Level)**
- Core Flight: ₹18,500
- AI System (Pi 4): ₹14,800
- Communication: ₹3,500
- Misc: ₹3,000
- **TOTAL: ₹39,800** ✅ (Fits in budget!)

**OPTION B: Jetson Nano Based (Recommended)**
- Core Flight: ₹18,500
- AI System (Jetson): ₹18,300
- Communication: ₹3,500
- Misc: ₹3,000
- **TOTAL: ₹43,300** ✅ (Slightly higher but worth it)

**OPTION C: Phased Approach (Smart!)**
- Phase 1: Start with Pi 4 (₹39,800)
- Phase 2: Upgrade to Jetson later if needed (₹46,800)
- **Start: ₹39,800, Upgrade: +₹7,000**

---

## 🎯 RECOMMENDED APPROACH FOR SOLO DEVELOPER

### Strategy: Software-First, Hardware-Later

**WEEK 1-2: Software Development (₹0 cost)**
- Setup development environment on your laptop
- Train AI models using Google Colab (free)
- Develop detection algorithms
- Build ground station software
- Test with webcam

**WEEK 3: Order Components (₹40,000)**
- Order all components from list
- Delivery takes 3-7 days
- Continue software development

**WEEK 4-5: Hardware Assembly**
- Assemble drone while AI development continues
- Test flight controller with basic flight
- Integrate camera and Pi/Jetson

**WEEK 6-7: Integration**
- Combine AI software with hardware
- Implement autonomous features
- Test end-to-end system

**WEEK 8-9: Testing & Optimization**
- Flight tests
- Fix bugs
- Optimize battery life

**WEEK 10: Demo Preparation**
- Create presentation
- Practice demo
- Prepare backups

---

## 🛒 WHERE TO BUY IN INDIA

### Online Stores (Recommended)
1. **Robu.in** - Best for drone components, sensors
2. **Amazon.in** - Fast delivery, batteries, electronics
3. **Robocraze.com** - Raspberry Pi, Jetson Nano
4. **Probots.co.in** - Drone parts
5. **BangGood.in** - Cheap parts (slow delivery)

### Local Options
- **Lamington Road, Mumbai** - Electronics market
- **Nehru Place, Delhi** - Computer hardware
- **SP Road, Bangalore** - Electronics
- **Richie Street, Chennai** - Electronics
- **Any local electronics shop** - Basic components

---

## ⚠️ COST-SAVING TIPS

1. **Start with Pi 4, upgrade to Jetson later**
   - Pi 4 can run YOLO at 5-8 FPS (good enough for demo)
   - Save ₹3,500 initially

2. **Use APM 2.8 instead of Pixhawk 4**
   - Save ₹4,500
   - Still very capable

3. **Skip thermal camera for now**
   - Save ₹35,000
   - Add in Version 2.0 if project wins

4. **Use ultrasonic sensors instead of LiDAR**
   - Save ₹7,000
   - Basic obstacle detection still works

5. **3D print mounts at college/library**
   - Many colleges have 3D printers
   - Free or ₹100-200

6. **Buy from local market where possible**
   - Wires, connectors, basic electronics
   - Cheaper than online

---

## 🎓 SMART ALTERNATIVES FOR STUDENTS

### If Budget is REALLY Tight (₹30K)

**Option: Start with Simulation + Minimal Hardware**

**What to buy: (₹28,000)**
- Jetson Nano: ₹12,000
- Camera + mount: ₹4,000
- LoRa modules: ₹1,800
- Small test drone (₹10K range): ₹10,000
- Misc: ₹200

**Demo Strategy:**
1. **Show AI working** on Jetson with camera (real-time detection)
2. **Show communication** via LoRa
3. **Show small drone flying** (even if AI not on drone yet)
4. **Explain integration plan**
5. **Use simulation** for full autonomous demo

**Result:** Still impressive! Shows you understand the system.

---

## 📦 RECOMMENDED FIRST ORDER (₹40K Total)

**Priority 1: AI System (start immediately)**
- [ ] Jetson Nano 4GB: ₹12,000
- [ ] Raspberry Pi Camera v2: ₹2,500
- [ ] 128GB SD card: ₹1,200
- [ ] Cooling fan: ₹300
- [ ] Power bank: ₹800
- **Subtotal: ₹16,800**

**Priority 2: Drone Platform**
- [ ] F450 kit with motors: ₹5,500
- [ ] APM 2.8: ₹3,500
- [ ] FlySky transmitter: ₹3,000
- [ ] GPS: ₹1,800
- [ ] Batteries (2x): ₹3,000
- [ ] Charger: ₹2,400
- [ ] Props: ₹500
- **Subtotal: ₹19,700**

**Priority 3: Integration**
- [ ] LoRa (2x): ₹1,800
- [ ] Sensors: ₹700
- [ ] Wires & misc: ₹1,000
- **Subtotal: ₹3,500**

**GRAND TOTAL: ₹40,000** ✅

---

## 🚀 ACTION PLAN FOR YOU

### TODAY:
1. ✅ Read this document
2. ✅ Decide: Pi 4 or Jetson Nano?
3. ✅ Finalize budget
4. ✅ Create shopping cart

### THIS WEEK:
1. Order Priority 1 components (AI system)
2. Setup development environment on laptop
3. Start learning YOLO, TensorFlow
4. Download sample datasets

### NEXT WEEK:
1. Order Priority 2 (drone) when AI setup works
2. Continue AI development
3. Start presentation outline

---

## 💡 PRO TIP FOR COMPETITION

**Even if full hardware integration doesn't work perfectly:**

You can still WIN by showing:
1. ✅ **Working AI detection** (person, vehicle detection on camera)
2. ✅ **Physical drone** (even if basic flight only)
3. ✅ **Clear architecture** (how it WILL work when integrated)
4. ✅ **Strong presentation** (problem, solution, impact)
5. ✅ **Technical depth** (you understand edge AI, autonomous flight)

**Judges know student projects have constraints!**
They value:
- Innovation in approach
- Technical understanding
- Practical thinking
- Good execution within limits

---

## ❓ QUESTIONS TO DECIDE NOW

1. **Jetson Nano (₹43K total) vs Pi 4 (₹40K total)?**
   - My recommendation: Jetson (faster AI, more impressive)
   - But Pi 4 works too!

2. **When to order?**
   - Order AI components NOW (can start work immediately)
   - Order drone after 1 week (gives you learning time)

3. **Need laptop for development?**
   - Yes, any Windows/Linux laptop works
   - We'll setup software next

---

Ready to proceed? Batao kya decision liya - main next steps batata hoon! 🚀

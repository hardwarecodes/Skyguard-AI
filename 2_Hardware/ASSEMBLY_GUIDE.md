# 🔧 SkyGuard AI - Hardware Assembly Guide

## Complete Step-by-Step Assembly Instructions

---

## ⚠️ SAFETY FIRST!

### LiPo Battery Safety Rules

```
✅ DO:
- Charge in fireproof LiPo bag
- Monitor while charging
- Store at 3.8V per cell (storage mode)
- Check for damage before use
- Use proper balance charger

❌ DON'T:
- Never overcharge (>4.2V/cell)
- Never puncture or drop
- Never charge unattended
- Never use if swollen/puffy
- Never discharge below 3.0V/cell

🔥 DANGER: LiPo fires cannot be extinguished with water!
Keep sand or Class D fire extinguisher nearby.
```

---

## 📦 COMPONENTS CHECKLIST

### Frame & Structure
- [ ] F450 drone frame (4 arms + center plates)
- [ ] Landing gear
- [ ] Mounting screws & standoffs
- [ ] Propeller guards (optional but recommended)

### Propulsion
- [ ] 4x Brushless motors (2212 920KV or similar)
- [ ] 4x ESCs (30A Electronic Speed Controllers)
- [ ] 8x Propellers (2 CW + 2 CCW, plus 4 spares)
- [ ] Motor mount screws

### Electronics
- [ ] Flight controller (APM 2.8 or Pixhawk 4)
- [ ] GPS module with mast
- [ ] Power distribution board
- [ ] Voltage/current sensor
- [ ] XT60 connectors

### AI System
- [ ] NVIDIA Jetson Nano 4GB (or Raspberry Pi 4)
- [ ] Raspberry Pi Camera Module v2
- [ ] Camera gimbal (2-axis servo)
- [ ] MicroSD card (128GB)
- [ ] Cooling fan + heatsink
- [ ] Power bank (10000mAh) for AI board

### Communication
- [ ] 2x LoRa modules (SX1278 433MHz)
- [ ] FlySky FS-i6 transmitter + receiver
- [ ] Antennas

### Power
- [ ] 3S or 4S LiPo battery (2200-5000mAh)
- [ ] LiPo balance charger
- [ ] LiPo fireproof bag
- [ ] Battery alarm/checker

### Tools & Supplies
- [ ] Phillips screwdriver set
- [ ] Hex key (Allen wrench) set
- [ ] Soldering iron + solder
- [ ] Wire strippers
- [ ] Zip ties (lots!)
- [ ] Double-sided foam tape
- [ ] Heat shrink tubing
- [ ] Multimeter
- [ ] Hot glue gun

---

## 🔨 ASSEMBLY STEPS

### PHASE 1: FRAME ASSEMBLY (Week 5, Day 1-2)

#### Step 1: Prepare Workspace
```
1. Clear large flat table/desk
2. Lay out all components
3. Check nothing is missing
4. Organize screws by size
5. Have tools ready
```

#### Step 2: Assemble Frame Base
```
1. Identify top and bottom center plates
2. Install 4 standoffs between plates (usually 4-6 inches)
3. Tighten with Allen key
4. Result: Two-level structure
```

#### Step 3: Attach Arms
```
For each of 4 arms:
1. Align arm holes with center plate holes
2. Insert screws from top
3. Add lock washer + nut from bottom
4. Tighten (not too tight - metal can crack!)
5. Ensure all arms at same angle (90° apart)

⚠️ IMPORTANT: Arms should be symmetrical!
Use protractor if unsure.
```

#### Step 4: Mount Motors
```
For each motor:
1. Identify motor rotation direction:
   - Check motor wire colors or markings
   - Motors 1 & 4: CW (clockwise)
   - Motors 2 & 3: CCW (counter-clockwise)

2. Mount motor on arm tip:
   - 4 screws per motor
   - Motor wires face inward toward center
   - Use thread-lock compound (optional)
   - Tighten well (motors vibrate!)

3. Motor numbering (front view):
        Front
         ▲
    3(CCW) 1(CW)
         X
    2(CCW) 4(CW)
```

#### Step 5: Install Propellers
```
⚠️ CRITICAL: Wrong props = crash!

Propeller types:
- CW props: One set (usually labeled or black)
- CCW props: Other set (usually labeled or white)

Installation:
1. Motor 1 & 4: CW propellers
2. Motor 2 & 3: CCW propellers
3. Push prop onto motor shaft
4. Secure with prop nut (hand-tight first)
5. Use prop wrench to fully tighten
6. Test: Spin by hand - should spin freely

How to identify prop direction:
- High edge leads (like airplane wing)
- If labeled: "R" = CW, "L" = CCW
```

---

### PHASE 2: ELECTRONICS INSTALLATION (Week 5, Day 3-4)

#### Step 6: Mount Flight Controller

```
⚠️ IMPORTANT: Flight controller needs vibration dampening!

1. Cut 4 pieces of double-sided foam tape (1cm x 1cm)
2. Stick to bottom corners of flight controller
3. Position on center plate:
   - Arrow pointing FORWARD
   - Level and centered
   - No wires underneath

4. Connect GPS to flight controller:
   - Usually a single multi-pin cable
   - Plug into GPS port

5. Mount GPS on mast:
   - GPS should be AWAY from other electronics
   - Arrow pointing forward
   - Keep flat for best signal
   - Attach mast to frame with zip ties
```

#### Step 7: Wire ESCs to Motors

```
Each ESC has 3 thick wires for motor:

1. Connect any ESC wire to any motor wire (3 connections)
2. Use heat shrink or solder + insulate
3. Secure wires to arm with zip ties
4. Leave some slack (don't pull tight)

⚠️ Motor spins wrong way?
Fix: Swap ANY TWO of the three motor wires
```

#### Step 8: Power Distribution

```
1. Install power distribution board (PDB):
   - Usually between center plates
   - Connects battery to ESCs
   - May have built-in voltage regulator

2. Solder ESC power wires to PDB:
   - Red to + pads
   - Black to - pads
   - One ESC per arm position

3. Connect battery lead:
   - XT60 connector to PDB
   - Add voltage sensor inline
   - Route wires neatly

4. Add power module for flight controller:
   - Taps power from PDB
   - Provides regulated 5V
   - Measures voltage/current
```

#### Step 9: Connect ESCs to Flight Controller

```
Each ESC has 3 thin wires (signal, +5V, GND):

Wire colors:
- White/Yellow/Orange = Signal
- Red = +5V
- Black/Brown = Ground

Connection:
Motor 1 → Output 1 on flight controller
Motor 2 → Output 2
Motor 3 → Output 3
Motor 4 → Output 4

⚠️ Mind the polarity:
- Signal wire to innermost pin
- Ground to outermost pin
```

#### Step 10: Install Receiver

```
1. Mount receiver on frame (anywhere with clearance)
2. Connect to flight controller:
   Ch1 (Aileron) → Ch1 on FC
   Ch2 (Elevator) → Ch2
   Ch3 (Throttle) → Ch3
   Ch4 (Rudder) → Ch4
   Ch5 (Aux) → Ch5 (mode switch)

3. Bind receiver to transmitter:
   - Follow transmitter manual
   - Usually: Hold bind button, power on
   - LED should go solid when bound

4. Secure with zip ties or velcro
5. Keep antenna away from carbon fiber
```

---

### PHASE 3: AI SYSTEM INTEGRATION (Week 6, Day 1-3)

#### Step 11: Mount Jetson Nano / Raspberry Pi

```
1. 3D print or fabricate mounting plate:
   - Size: ~10cm x 12cm
   - 4 holes for standoffs
   - Holes for zip-tie attachment

2. Install standoffs on mounting plate
3. Secure Jetson/Pi to standoffs
4. Attach cooling fan to heatsink
5. Insert microSD card

6. Mount plate under center frame:
   - Use zip ties through frame holes
   - Keep away from propellers!
   - Allow airflow for cooling
   - Jetson should be accessible

Weight balance:
- Keep centered fore-aft
- Check drone balances on finger
```

#### Step 12: Install Camera

```
1. Assemble camera gimbal:
   - Usually 2 servos (pitch & roll)
   - Follow gimbal instructions

2. Mount camera to gimbal
3. Connect camera ribbon cable to Jetson/Pi:
   - Push gently into CSI port
   - Lock clip in place

4. Mount gimbal to front of drone:
   - Use gimbal mounting bracket
   - Secure with screws
   - Camera faces forward, slightly down (15-30°)

5. Route camera cable:
   - Zip-tie to frame
   - Leave slack for vibration
   - Avoid propellers!
```

#### Step 13: Power for AI System

```
Option A: Separate power bank (RECOMMENDED for testing)
1. Mount 10000mAh power bank on frame
2. Connect to Jetson/Pi via USB-C or micro-USB
3. Secure with velcro straps
4. Can be charged separately

Option B: Step-down converter from drone battery
1. Install DC-DC buck converter (12V → 5V 3A+)
2. Input from flight battery
3. Output to Jetson/Pi
4. More elegant but complex

⚠️ Option A recommended for beginners!
```

#### Step 14: Install LoRa Module

```
On Drone (connect to Jetson/Pi GPIO):
1. LoRa module pins to GPIO:
   VCC → 3.3V (Pin 1)
   GND → GND (Pin 6)
   MISO → GPIO 9 (Pin 21)
   MOSI → GPIO 10 (Pin 19)
   SCK → GPIO 11 (Pin 23)
   NSS → GPIO 8 (Pin 24)
   RST → GPIO 25 (Pin 22)
   DIO0 → GPIO 4 (Pin 7)

2. Mount module away from GPS (interference)
3. Attach antenna (SMA connector)
4. Secure with foam tape

Ground Station:
1. LoRa module to Arduino or USB adapter
2. Connect to laptop via USB
3. Install drivers/libraries
```

---

### PHASE 4: WIRING & CABLE MANAGEMENT (Week 6, Day 4)

#### Step 15: Organize All Wiring

```
Goals:
- No loose wires
- Nothing near propellers
- Clean and maintainable
- Allows access for changes

Steps:
1. Group related wires together
2. Use zip ties every 5-10cm
3. Route along frame arms/body
4. Label important connections
5. Trim excess zip tie ends

Pro tips:
- Color-code with tape (power=red, signal=blue, etc.)
- Leave some slack for vibration
- Use velcro for removable components
- Take photos for reference
```

#### Step 16: Final Checks

```
Visual Inspection:
[ ] All screws tight
[ ] No loose wires
[ ] Propellers correct direction
[ ] Battery secure (velcro strap)
[ ] GPS mounted high
[ ] All connectors plugged in
[ ] Camera pointing forward
[ ] Center of gravity balanced

Electrical Check (PROPS OFF!):
[ ] Flight controller LED on
[ ] GPS LED blinking (searching)
[ ] Receiver bound (solid LED)
[ ] ESCs beep on startup
[ ] Motor direction correct (test each)
[ ] Battery voltage correct (multimeter)
[ ] Jetson/Pi boots up
[ ] Camera works (test image)

⚠️ DO NOT install propellers until software configured!
```

---

## 🎛️ WEIGHT & BALANCE

### Weight Budget

```
Target total weight: < 2kg for good flight

Typical weights:
- Frame + motors: 800g
- Electronics: 400g
- Battery (3S 2200mAh): 200g
- Jetson Nano + camera: 200g
- Misc (wires, mounts): 200g
- TOTAL: ~1.8kg ✓

If overweight:
- Use smaller battery
- Use Pi Zero instead of Pi 4
- Remove non-essential components
- Carbon fiber frame lighter than plastic
```

### Center of Gravity

```
Test balance:
1. Find center point of frame (usually center of X)
2. Balance drone on finger at that point
3. Should be level (not nose/tail heavy)

If unbalanced:
- Move battery forward/back
- Reposition heavy components
- Add small weights opposite side
```

---

## 🔌 WIRING DIAGRAMS

### Flight Controller Connections

```
Battery →
  ↓
Power Distribution Board
  ├→ ESC 1 → Motor 1
  ├→ ESC 2 → Motor 2
  ├→ ESC 3 → Motor 3
  ├→ ESC 4 → Motor 4
  └→ Power Module → Flight Controller
                        ├→ GPS Module
                        ├→ Receiver (from Transmitter)
                        └→ Output pins → ESC signals
```

### AI System Connections

```
Power Bank (or Buck Converter)
  ↓
Jetson Nano / Raspberry Pi
  ├→ Camera (CSI ribbon cable)
  ├→ LoRa Module (GPIO pins)
  ├→ (Optional) Flight Controller (via MAVLink/USB)
  └→ Cooling Fan (GPIO power)
```

---

## 📸 ASSEMBLY PHOTOS (Take as you build!)

**Recommended photos:**
1. Bare frame assembled
2. Motors mounted
3. Flight controller installed
4. Wiring progress
5. AI system mounted
6. Final assembled drone (no props)
7. With propellers (for demo)
8. Underside view

**Use these for:**
- Documentation
- Troubleshooting
- Presentation
- Portfolio

---

## ✅ PRE-FLIGHT CHECKLIST (Print this!)

**Before EVERY flight:**

```
Visual:
[ ] Frame intact (no cracks)
[ ] Propellers secure & undamaged
[ ] Motors spin freely
[ ] All screws tight
[ ] Wires secure
[ ] Battery secure
[ ] Camera clean

Electrical:
[ ] Battery voltage good (>11V for 3S, >14V for 4S)
[ ] Flight controller powered
[ ] GPS lock (solid LED, >6 satellites)
[ ] Receiver bound (solid LED)
[ ] Jetson/Pi booted (LED on)
[ ] Transmitter on & charged

Environment:
[ ] Open area (10m+ clear radius)
[ ] No people/animals nearby
[ ] Wind <20 km/h
[ ] No rain
[ ] Good visibility
[ ] Permission to fly (if needed)

Safety:
[ ] Fire extinguisher nearby
[ ] First aid kit
[ ] Phone charged
[ ] Someone informed of flight
[ ] Emergency plan discussed
```

---

## 🔧 TROUBLESHOOTING

### Common Issues

**Motor won't spin:**
- Check ESC connections
- Check motor wires (try swapping two)
- Check ESC power from PDB
- Test motor with another ESC

**Drone tilts/flips on takeoff:**
- Wrong propeller direction → Check CW/CCW
- Wrong motor direction → Swap two motor wires
- Flight controller orientation wrong → Arrow must point forward
- Accelerometer not calibrated → Recalibrate in software

**No GPS lock:**
- GPS must be outside with clear sky view
- Keep away from metal/electronics
- Wait 1-3 minutes
- Check GPS cable connection

**Camera not detected:**
- Ribbon cable fully inserted
- Camera enabled in config (Jetson/Pi)
- Try different CSI port

**Jetson overheats:**
- Ensure heatsink attached properly
- Fan running (check GPIO power)
- Reduce AI processing load
- Better airflow

**LoRa not communicating:**
- Check frequency (433/868/915 MHz match)
- Antenna connected
- GPIO pins correct
- Ground station LoRa also powered

---

## 📐 SPECIFICATIONS

**Final Drone Specs (typical):**

| Parameter | Value |
|-----------|-------|
| Wheelbase | 450mm |
| Weight | 1.8 kg |
| Max takeoff weight | 2.2 kg |
| Flight time (no AI) | 25-30 min |
| Flight time (with AI) | 18-22 min |
| Max speed | 15 m/s |
| Max wind | 20-25 km/h |
| Operating temp | 0-40°C |
| Communication range | 500m (RC), 2-5km (LoRa) |
| Camera resolution | 1080p @ 30fps |
| Detection range | 0-100m |

---

## 🎓 TIPS FOR SUCCESS

### Do's ✅
- Take your time (don't rush!)
- Take photos at each step
- Label wires with tape
- Test each subsystem before integration
- Keep spare parts (props, wires, connectors)
- Document your build

### Don'ts ❌
- Don't over-tighten (strip threads)
- Don't connect battery until ready
- Don't skip calibration steps
- Don't fly indoors (until expert)
- Don't fly over people ever
- Don't ignore warning signs (smells, heat, sparks)

---

## 🆘 EMERGENCY PROCEDURES

### During Assembly

**If you smell burning:**
1. Disconnect battery immediately
2. Check all connections
3. Look for short circuits
4. Use multimeter to check voltages

**If component is hot:**
1. Power off
2. Check wire gauge (too thin?)
3. Check current draw
4. Add heat sinks if needed

### During Flight Testing

**If drone won't respond:**
1. Cut throttle to zero
2. Switch to manual mode
3. If uncontrollable, cut power (land hard better than flyaway)

**If low battery alarm:**
1. Land immediately
2. Don't try to fly back if far
3. Walk to retrieve if needed

**If fire (LiPo):**
1. Don't use water!
2. Use sand or Class D extinguisher
3. Let it burn out if safe to do so
4. Clear area

---

## 📚 NEXT STEPS

After assembly:
1. **Flight Controller Calibration** (see 3_Flight_Software folder)
2. **Motor Testing** (with props OFF!)
3. **Sensor Calibration** (compass, accelerometer, GPS)
4. **Jetson Software Setup** (see 1_AI_Development folder)
5. **First Hover Test** (outdoors, no AI, just basic flight)
6. **AI Integration Testing** (ground tests first!)
7. **Full System Test** (all components together)

**Remember:** Walk before you run!
- Master manual flight before autonomous
- Test AI on ground before in flight
- Start with short flights, gradually increase

---

## ✅ ASSEMBLY COMPLETE!

**Congratulations!** You've built a drone with AI!

**Document your achievement:**
- Take professional photos
- Record assembly video time-lapse
- Write build log
- Share on social media
- Use in portfolio/resume

**You're now ready for software configuration and flight testing!**

---

*Assembly time: ~15-20 hours for first build*
*Difficulty: Intermediate (with our guide!)*
*Cost: ₹18,000 - ₹43,000 depending on components*

**Good luck! Fly safe! 🚁**

"""
SkyGuard AI - Drone Flight Simulator
Professional visualization of autonomous patrol and detection
"""

import pygame
import random
import math
from datetime import datetime

# Initialize Pygame
pygame.init()

# Display settings
WIDTH, HEIGHT = 1400, 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SkyGuard AI - Autonomous Drone Simulator")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 150, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
GRAY = (50, 50, 50)
CYAN = (0, 255, 255)

# Fonts
font_large = pygame.font.Font(None, 42)
font_medium = pygame.font.Font(None, 32)
font_small = pygame.font.Font(None, 24)

class Drone:
    def __init__(self):
        self.x = 150
        self.y = 150
        self.size = 25
        self.speed = 2.5
        self.waypoints = [
            (250, 250),
            (1000, 250),
            (1000, 600),
            (250, 600)
        ]
        self.current_waypoint = 0
        self.battery = 100.0
        self.altitude = 15  # meters
        self.status = "PATROLLING"
        self.mode = "AUTO"
        self.speed_mps = 5.0  # meters per second
        self.detection_radius = 120

    def move(self):
        if self.current_waypoint < len(self.waypoints):
            target_x, target_y = self.waypoints[self.current_waypoint]

            # Move towards waypoint
            dx = target_x - self.x
            dy = target_y - self.y
            distance = math.sqrt(dx**2 + dy**2)

            if distance < 10:  # Reached waypoint
                self.current_waypoint += 1
                if self.current_waypoint >= len(self.waypoints):
                    self.current_waypoint = 0  # Loop back
            else:
                self.x += (dx / distance) * self.speed
                self.y += (dy / distance) * self.speed

        # Battery drain
        self.battery -= 0.008
        if self.battery < 20:
            self.status = "LOW BATTERY - RTH"
            self.mode = "RTH"
        elif self.battery < 0:
            self.battery = 0
            self.status = "BATTERY DEPLETED"

    def draw(self, screen):
        # Draw detection radius
        pygame.draw.circle(screen, GREEN, (int(self.x), int(self.y)),
                          self.detection_radius, 1)

        # Draw drone body
        pygame.draw.circle(screen, BLUE, (int(self.x), int(self.y)), self.size)

        # Draw propellers (rotating effect)
        prop_offset = 15
        props = [
            (self.x - prop_offset, self.y - prop_offset),
            (self.x + prop_offset, self.y - prop_offset),
            (self.x - prop_offset, self.y + prop_offset),
            (self.x + prop_offset, self.y + prop_offset)
        ]

        for prop in props:
            pygame.draw.circle(screen, WHITE, (int(prop[0]), int(prop[1])), 8, 2)

        # Draw direction indicator
        if self.current_waypoint < len(self.waypoints):
            target_x, target_y = self.waypoints[self.current_waypoint]
            dx = target_x - self.x
            dy = target_y - self.y
            if dx != 0 or dy != 0:
                dist = math.sqrt(dx**2 + dy**2)
                end_x = self.x + (dx / dist) * 30
                end_y = self.y + (dy / dist) * 30
                pygame.draw.line(screen, YELLOW,
                               (int(self.x), int(self.y)),
                               (int(end_x), int(end_y)), 3)

class Target:
    def __init__(self, x, y, type_name, threat_level):
        self.x = x
        self.y = y
        self.type = type_name
        self.detected = False
        self.threat_level = threat_level  # "LOW", "MEDIUM", "HIGH"
        self.detection_time = None

    def draw(self, screen):
        if self.threat_level == "HIGH":
            color = RED
            size = 20
        elif self.threat_level == "MEDIUM":
            color = ORANGE
            size = 18
        else:
            color = YELLOW
            size = 15

        if self.detected:
            # Pulsing effect when detected
            import time
            pulse = int(abs(math.sin(time.time() * 3)) * 10)
            size += pulse

        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), size)

        # Draw icon/label
        label = font_small.render(self.type, True, WHITE)
        screen.blit(label, (self.x - 30, self.y - 40))

        if self.detected:
            # Draw detection box
            box_size = 40
            pygame.draw.rect(screen, color,
                           (int(self.x - box_size/2), int(self.y - box_size/2),
                            box_size, box_size), 2)

class Alert:
    def __init__(self, message, threat_level, timestamp):
        self.message = message
        self.threat_level = threat_level
        self.timestamp = timestamp
        self.lifetime = 250  # frames to display

def draw_construction_site(screen):
    """Draw background representing construction site"""
    # Grid
    for i in range(0, WIDTH, 60):
        pygame.draw.line(screen, GRAY, (i, 0), (i, HEIGHT))
    for i in range(0, HEIGHT, 60):
        pygame.draw.line(screen, GRAY, (0, i), (WIDTH, i))

    # Buildings (rectangles)
    buildings = [
        (100, 700, 150, 150),
        (900, 650, 200, 200),
        (500, 700, 120, 150)
    ]

    for bldg in buildings:
        pygame.draw.rect(screen, (40, 40, 40), bldg)
        pygame.draw.rect(screen, WHITE, bldg, 2)

def draw_ui(screen, drone, alerts, frame_count, detections):
    """Draw user interface overlay"""
    # Header bar
    header_rect = pygame.Rect(0, 0, WIDTH, 80)
    pygame.draw.rect(screen, (20, 20, 40), header_rect)

    title = font_large.render("SkyGuard AI - Autonomous Surveillance Drone", True, CYAN)
    screen.blit(title, (20, 20))

    # Status panel (left side)
    panel_x, panel_y = 20, 100
    panel_width, panel_height = 320, 520

    pygame.draw.rect(screen, (20, 20, 40),
                    (panel_x, panel_y, panel_width, panel_height))
    pygame.draw.rect(screen, CYAN,
                    (panel_x, panel_y, panel_width, panel_height), 2)

    # Status title
    status_title = font_medium.render("DRONE STATUS", True, WHITE)
    screen.blit(status_title, (panel_x + 10, panel_y + 10))

    # Status items
    y_offset = panel_y + 60

    status_items = [
        ("Status:", drone.status, GREEN if "PATROL" in drone.status else ORANGE),
        ("Mode:", drone.mode, YELLOW),
        ("Battery:", f"{drone.battery:.1f}%",
         GREEN if drone.battery > 50 else (RED if drone.battery < 20 else ORANGE)),
        ("Altitude:", f"{drone.altitude:.1f}m", WHITE),
        ("Speed:", f"{drone.speed_mps:.1f} m/s", WHITE),
        ("Waypoint:", f"{drone.current_waypoint + 1}/{len(drone.waypoints)}", WHITE),
        ("Detections:", str(detections), YELLOW),
        ("GPS:", f"28.{random.randint(6000, 6200)}, 77.{random.randint(2000, 2200)}", WHITE),
    ]

    for label, value, color in status_items:
        label_surf = font_small.render(label, True, WHITE)
        value_surf = font_small.render(str(value), True, color)
        screen.blit(label_surf, (panel_x + 15, y_offset))
        screen.blit(value_surf, (panel_x + 150, y_offset))
        y_offset += 35

    # Battery bar
    battery_bar_y = y_offset + 10
    bar_width = panel_width - 30
    bar_height = 25

    pygame.draw.rect(screen, GRAY,
                    (panel_x + 15, battery_bar_y, bar_width, bar_height))

    battery_fill = int((drone.battery / 100) * bar_width)
    battery_color = GREEN if drone.battery > 50 else (RED if drone.battery < 20 else ORANGE)

    pygame.draw.rect(screen, battery_color,
                    (panel_x + 15, battery_bar_y, battery_fill, bar_height))

    pygame.draw.rect(screen, WHITE,
                    (panel_x + 15, battery_bar_y, bar_width, bar_height), 2)

    # Alert panel (right side)
    alert_panel_x = WIDTH - 450
    alert_panel_y = 100
    alert_panel_width = 420
    alert_panel_height = 720

    pygame.draw.rect(screen, (40, 20, 20),
                    (alert_panel_x, alert_panel_y,
                     alert_panel_width, alert_panel_height))
    pygame.draw.rect(screen, RED,
                    (alert_panel_x, alert_panel_y,
                     alert_panel_width, alert_panel_height), 2)

    # Alert title
    alert_title = font_medium.render("RECENT ALERTS", True, RED)
    screen.blit(alert_title, (alert_panel_x + 10, alert_panel_y + 10))

    # Display alerts
    alert_y = alert_panel_y + 60
    displayed_alerts = alerts[-15:]  # Show last 15 alerts

    for alert in displayed_alerts:
        # Threat level indicator
        if alert.threat_level == "HIGH":
            indicator_color = RED
        elif alert.threat_level == "MEDIUM":
            indicator_color = ORANGE
        else:
            indicator_color = YELLOW

        pygame.draw.circle(screen, indicator_color,
                          (alert_panel_x + 20, alert_y + 10), 6)

        # Alert timestamp
        time_surf = font_small.render(f"[{alert.timestamp}]", True, GRAY)
        screen.blit(time_surf, (alert_panel_x + 35, alert_y))

        # Alert message
        msg_surf = font_small.render(alert.message[:35], True, WHITE)
        screen.blit(msg_surf, (alert_panel_x + 35, alert_y + 25))

        alert_y += 55

    # Frame counter
    frame_text = font_small.render(f"Frame: {frame_count}", True, GRAY)
    screen.blit(frame_text, (WIDTH - 150, HEIGHT - 30))

# Initialize game objects
drone = Drone()
targets = [
    Target(350, 350, "Person", "HIGH"),
    Target(750, 400, "Vehicle", "MEDIUM"),
    Target(850, 550, "Person", "HIGH"),
    Target(450, 500, "Equipment", "LOW"),
    Target(600, 300, "Person", "HIGH"),
]

alerts = []
detection_count = 0

# Game loop
clock = pygame.time.Clock()
running = True
frame_count = 0

print("🚁 SkyGuard AI Simulator Starting...")
print("="*60)
print("Controls:")
print("  - ESC: Exit simulation")
print("  - SPACE: Pause/Resume")
print("  - R: Reset simulation")
print("="*60)

paused = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:
                paused = not paused
            elif event.key == pygame.K_r:
                # Reset
                drone = Drone()
                targets = [
                    Target(350, 350, "Person", "HIGH"),
                    Target(750, 400, "Vehicle", "MEDIUM"),
                    Target(850, 550, "Person", "HIGH"),
                    Target(450, 500, "Equipment", "LOW"),
                    Target(600, 300, "Person", "HIGH"),
                ]
                alerts = []
                detection_count = 0
                frame_count = 0

    if not paused:
        frame_count += 1

        # Update drone
        drone.move()

        # Check for detections
        for target in targets:
            distance = math.sqrt((drone.x - target.x)**2 + (drone.y - target.y)**2)

            if distance < drone.detection_radius and not target.detected:
                target.detected = True
                target.detection_time = datetime.now().strftime("%H:%M:%S")

                detection_count += 1

                alert_msg = f"{target.type} detected"
                alert = Alert(alert_msg, target.threat_level, target.detection_time)
                alerts.append(alert)

                drone.status = "INVESTIGATING"

                print(f"🚨 [{target.detection_time}] ALERT: {target.type} detected "
                      f"({target.threat_level} threat)")

        # Update alert lifetimes
        for alert in alerts:
            alert.lifetime -= 1
        alerts = [a for a in alerts if a.lifetime > 0]

    # Draw everything
    screen.fill(BLACK)

    # Draw site
    draw_construction_site(screen)

    # Draw waypoints
    for i, waypoint in enumerate(drone.waypoints):
        pygame.draw.circle(screen, GREEN, waypoint, 12, 2)
        wp_label = font_small.render(f"WP{i+1}", True, GREEN)
        screen.blit(wp_label, (waypoint[0] + 15, waypoint[1] - 10))

        # Draw path
        if i < len(drone.waypoints) - 1:
            next_wp = drone.waypoints[i + 1]
            pygame.draw.line(screen, GRAY, waypoint, next_wp, 1)
        else:
            pygame.draw.line(screen, GRAY, waypoint, drone.waypoints[0], 1)

    # Draw targets
    for target in targets:
        target.draw(screen)

    # Draw drone
    drone.draw(screen)

    # Draw UI
    draw_ui(screen, drone, alerts, frame_count, detection_count)

    # Pause indicator
    if paused:
        pause_surf = font_large.render("PAUSED", True, YELLOW)
        screen.blit(pause_surf, (WIDTH//2 - 80, HEIGHT//2))

    pygame.display.flip()
    clock.tick(60)  # 60 FPS

# Cleanup
pygame.quit()

print("\n" + "="*60)
print("📊 SIMULATION SUMMARY")
print("="*60)
print(f"Total frames: {frame_count}")
print(f"Detections made: {detection_count}")
print(f"Alerts generated: {len([a for a in alerts])}")
print(f"Final battery: {drone.battery:.1f}%")
print("="*60)
print("✅ Simulation ended successfully")

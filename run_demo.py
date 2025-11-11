"""
SkyGuard AI - Demo Launcher
Quick launcher for all demo scripts
"""

import os
import subprocess
import sys

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_menu():
    clear_screen()
    print("="*70)
    print("🚁 SkyGuard AI - Demo Launcher")
    print("="*70)
    print()
    print("Choose a demo to run:")
    print()
    print("AI DETECTION DEMOS:")
    print("  1. First Detection Test (Basic AI detection)")
    print("  2. Person Counter (Count people in frame)")
    print("  3. Safety Gear Detector (Helmet detection simulation)")
    print("  4. Zone Monitor (Restricted area detection)")
    print()
    print("SIMULATION:")
    print("  5. Drone Simulator (Autonomous patrol simulation)")
    print()
    print("WEB DASHBOARD:")
    print("  6. Ground Station (Web-based control panel)")
    print()
    print("SYSTEM:")
    print("  7. Run System Test (Test all components)")
    print("  8. Install Dependencies (Run installation)")
    print()
    print("  0. Exit")
    print()
    print("="*70)

def run_script(script_path, description):
    print(f"\n🚀 Starting: {description}")
    print("="*70)
    print(f"Script: {script_path}")
    print("="*70)
    print("\nPress Ctrl+C to stop\n")

    try:
        subprocess.run([sys.executable, script_path])
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo stopped by user")
    except FileNotFoundError:
        print(f"\n❌ Error: Script not found at {script_path}")
        print("Please make sure all files are present.")
    except Exception as e:
        print(f"\n❌ Error running demo: {e}")

    input("\nPress Enter to return to menu...")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice (0-8): ").strip()

        if choice == '1':
            run_script('1_AI_Development/scripts/first_test.py',
                      'First Detection Test')

        elif choice == '2':
            run_script('1_AI_Development/scripts/person_counter.py',
                      'Person Counter')

        elif choice == '3':
            run_script('1_AI_Development/scripts/safety_gear_detector.py',
                      'Safety Gear Detector')

        elif choice == '4':
            run_script('1_AI_Development/scripts/zone_monitor.py',
                      'Zone Monitor')

        elif choice == '5':
            run_script('simulation/drone_simulator.py',
                      'Drone Simulator')

        elif choice == '6':
            print("\n🌐 Starting Web Dashboard...")
            print("="*70)
            print("Web server will start at: http://localhost:5000")
            print("Open this URL in your browser")
            print("="*70)
            print("\nPress Ctrl+C to stop server\n")

            try:
                os.chdir('4_Communication/ground_station_web')
                subprocess.run([sys.executable, 'app.py'])
                os.chdir('../..')
            except KeyboardInterrupt:
                print("\n\n⚠️  Server stopped")
                os.chdir('../..')
            except Exception as e:
                print(f"\n❌ Error: {e}")
                os.chdir('../..')

            input("\nPress Enter to return to menu...")

        elif choice == '7':
            run_script('5_Testing/system_test.py',
                      'System Test')

        elif choice == '8':
            run_script('install.py',
                      'Dependency Installation')

        elif choice == '0':
            print("\n👋 Thank you for using SkyGuard AI!")
            print("="*70)
            sys.exit(0)

        else:
            print("\n❌ Invalid choice. Please enter 0-8.")
            input("Press Enter to continue...")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)

#!/usr/bin/env python3
"""
Launcher for Modern System Monitoring Dashboard
"""

import subprocess
import sys

if __name__ == "__main__":
    print("=" * 80)
    print("Modern System Monitoring Dashboard - PySide6 + pyqtgraph".center(80))
    print("=" * 80)
    print("\nFeatures:")
    print("  ✓ Real-time CPU usage graph")
    print("  ✓ RAM and Swap memory indicators")
    print("  ✓ Disk usage per partition")
    print("  ✓ Top 15 processes by memory usage")
    print("  ✓ Live updated every second")
    print("\nLaunching dashboard...\n")
    
    try:
        subprocess.run([sys.executable, 'gui_monitor.py'])
    except KeyboardInterrupt:
        print("\n\nDashboard closed.")
        sys.exit(0)

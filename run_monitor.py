#!/usr/bin/env python3
"""
Quick launcher for System Monitoring Tool
Handles buffering and ensures proper output display
"""

import subprocess
import os
import sys

if __name__ == "__main__":
    print("=" * 80)
    print("Linux System Monitoring Tool".center(80))
    print("=" * 80)
    print("\nStarting monitoring dashboard...")
    print("Press Ctrl+C to exit\n")
    
    # Set unbuffered output for better real-time display
    env = os.environ.copy()
    env['PYTHONUNBUFFERED'] = '1'
    
    try:
        # Run the main monitor script with unbuffered output
        subprocess.run(
            [sys.executable, '-u', 'system_monitor.py'],
            env=env
        )
    except KeyboardInterrupt:
        print("\n\nMonitoring stopped by user.")
        sys.exit(0)

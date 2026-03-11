# Quick Start Guide

## Modern GUI Dashboard (Recommended)

The new PySide6 GUI provides a professional monitoring dashboard similar to GNOME System Monitor and htop.

### Launch with one command:
```bash
python gui_monitor.py
```

### What you'll see:
```
┌──────────────────────────────────────────────────────────────────┐
│ System Overview                                                  │
│ CPU: 45.2%  │  RAM: 3.42 GB / 3.92 GB (87.2%)  │  Uptime: 1h 43m
└──────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────┬──────────────────────────────┐
│  CPU Usage (Real-time)          │ Memory Usage                 │
│ ███████████░░░░░ 65%            │ RAM:  ████████████░░░ 87%   │
│                                 │ Swap: ██░░░░░░░░░░░░░░░░ 14%│
│  (120-second history graph)     │                              │
│                                 │ Disk Usage                   │
│                                 │ C:\  ██████████░░░░░░░ 83%  │
│                                 │ D:\  ████░░░░░░░░░░░░░░░ 40%│
└─────────────────────────────────┴──────────────────────────────┘

┌──────────────────────────────────────────────────────────────────┐
│ Top Processes (by Memory)                                        │
│ PID    │ Process Name       │ Memory %  │ CPU %                 │
│────────┼──────────────────┼──────────┼────────                │
│ 9036   │ Code.exe         │ 12.09    │ 15.2                  │
│ 8204   │ chrome.exe       │ 6.19     │ 8.5                   │
│ 4156   │ MsMpEng.exe      │ 5.64     │ 2.1                   │
│        │ (12 more...)     │          │                        │
└──────────────────────────────────────────────────────────────────┘
```

## Features

### System Overview (Top)
- CPU usage percentage
- RAM usage (current / total)
- System uptime

### CPU Graph (Left)
- Real-time CPU usage visualization
- 120 seconds of history
- Green line with filled area
- CPU frequency and core count

### Memory & Disk (Right)
- RAM progress bar (green → red)
- Swap progress bar (blue → orange)
- Per-partition disk usage
- Current/total capacity display

### Process Table (Bottom)
- Top 15 processes by memory usage
- PID, Name, Memory %, CPU %
- Color-coded by usage level:
  - 🟢 Green: Normal (< 5%)
  - 🟡 Yellow: Elevated (5-10%)
  - 🔴 Red: High (> 10%)

## Installation (One-time Setup)

```bash
# 1. Navigate to project directory
cd pysys

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the GUI
python gui_monitor.py
```

## Files Overview

| File | Purpose |
|------|---------|
| `gui_monitor.py` | Modern PySide6 GUI dashboard |
| `system_monitor.py` | CLI text-based monitor |
| `launch_gui.py` | GUI launcher script |
| `run_monitor.py` | CLI launcher script |
| `requirements.txt` | Project dependencies |

## Keyboard Shortcuts

- `Ctrl+C` - Exit the application
- `Alt+F4` - Close window (Windows/Linux)
- `Cmd+Q` - Close (macOS)

## Tips & Tricks

### Performance
- GUI uses ~150MB RAM, <3% CPU (typical)
- Perfect for keeping in background
- Minimal impact on system performance

### Process Filtering
- Table automatically sorts by memory usage
- Shows top 15 most memory-intensive processes
- CPU % updates in real-time

### Disk Monitoring
- Shows all mounted partitions
- Updates dynamically as drives change
- Color-coded progress bars for quick assessment

### Real-time Updates
- GUI refreshes every 1 second
- CLI refreshes every 5 seconds
- Smooth, responsive interface

## Comparison with Similar Tools

### vs htop
- Graphical interface instead of terminal
- More visual with progress bars and graphs
- Cross-platform support (Windows, Mac, Linux)
- Simpler to use for beginners

### vs GNOME System Monitor
- Lightweight, no heavy desktop dependencies
- Better process sorting and filtering
- Real-time CPU graph
- Pure Python implementation

### vs Task Manager (Windows)
- More focused on system monitoring
- Better process list organization
- Real-time CPU visualization
- Python-based, customizable

## Troubleshooting

### GUI window doesn't appear
```bash
# Run with explicit Python
python -u gui_monitor.py

# Or check if running headless
which python
python --version
```

### High CPU usage from monitor
- This is normal during high system load
- The monitor reflects actual system state
- If excessive, check system load first

### Missing dependencies
```bash
# Reinstall all dependencies
pip install --force-reinstall -r requirements.txt
```

### Permission errors
```bash
# Run with admin privileges
sudo python gui_monitor.py
```

## Next Steps

1. **Try the GUI**: `python gui_monitor.py`
2. **Explore Process Table**: Click to sort or filter
3. **Watch CPU Graph**: See real-time behavior
4. **Monitor Disk Usage**: Check partition health
5. **Customize**: Edit `gui_monitor.py` for your needs

## System Requirements

- Python 3.7+
- Windows, Linux, or macOS
- 100MB disk space
- 256MB RAM minimum

## Architecture

```
System Monitor Stack
│
├─ PySide6 (GUI Framework)
│  ├─ Main Window
│  ├─ Widgets (Progress Bars, Tables, etc)
│  └─ Stylesheet (Dark Theme)
│
├─ pyqtgraph (Real-time Graphing)
│  └─ CPU Usage Graph
│
└─ psutil (System Monitoring)
   ├─ CPU Info
   ├─ Memory Info
   ├─ Disk Info
   └─ Process Info
```

## Performance Impact

| Component | CPU | RAM | Disk |
|-----------|-----|-----|------|
| GUI Monitor | <3% | ~150MB | Minimal |
| CLI Monitor | <1% | ~30MB | Minimal |
| psutil lib | Varies | Included | Included |

## License & Contributing

Open source project - Free to use and modify!

**Ready to monitor? Run this:**

```bash
python gui_monitor.py
```

Enjoy! 🎉

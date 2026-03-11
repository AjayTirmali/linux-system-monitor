# Linux System Monitoring Tool

A comprehensive Python monitoring solution with both **CLI** and **modern GUI** versions. Monitor CPU, RAM, Disk usage, and running processes on a Linux/Windows system in real-time.

## Features

### Core Features (CLI & GUI)
- **CPU Monitoring**: Real-time CPU usage, per-core breakdown, frequency info
- **Memory Monitoring**: RAM usage, available memory, swap space statistics
- **Disk Monitoring**: All disk partitions with usage percentages
- **Process Monitoring**: Top processes sorted by memory/CPU usage
- **Network Monitoring**: Network interfaces and I/O statistics
- **System Uptime**: Boot time and system uptime duration

### GUI Features (Modern Dashboard)
- **Live CPU Graph**: Real-time pyqtgraph visualization (120 seconds history)
- **Progress Indicators**: RAM and Swap usage bars with color coding
- **Disk Widgets**: Per-partition disk usage displays
- **Process Table**: Top 15 processes with color-coded memory/CPU usage
- **System Overview**: Key metrics at a glance
- **Auto-refresh**: Updates every second
- **Dark Theme**: Professional, eye-friendly dark interface

## Technologies

### Core
- **Language**: Python 3.7+
- **System Monitoring**: psutil library
- **Cross-platform**: Works on Linux, Windows, macOS

### GUI (Modern Dashboard)
- **Framework**: PySide6 (Qt for Python)
- **Graphing**: pyqtgraph
- **Features**: Real-time plotting, responsive design

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone or download the repository:
```bash
cd pysys
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

This will install:
- `psutil>=5.9.0` - System monitoring
- `PySide6>=6.4.0` - Qt GUI framework
- `pyqtgraph>=0.13.0` - Real-time graphing

## Usage

### Modern GUI Dashboard (Recommended)

Launch the modern monitoring dashboard:

```bash
python gui_monitor.py
```

Or use the launcher script:

```bash
python launch_gui.py
```

The GUI dashboard provides:
- **Live CPU Graph** - Real-time visualization of CPU usage
- **Memory Indicators** - Progress bars for RAM and Swap
- **Disk Usage** - All partitions displayed
- **Process Table** - Top 15 processes with color-coded usage
- **System Overview** - Key metrics at the top
- **Auto-refresh** - Updates every second

### Command-Line Interface

For simple CLI monitoring:

```bash
python system_monitor.py
```

With unbuffered output for better display:

```bash
python -u system_monitor.py
```

The CLI displays a text-based dashboard that updates every 5 seconds with:
- CPU usage and frequency
- Memory and swap statistics
- All disk partitions
- Top 10 processes
- Network information
- System uptime

Press `Ctrl+C` to exit either interface.

## Detailed Metrics

### CPU Information
- Overall CPU usage percentage
- Number of physical and logical cores
- CPU frequency (current, min, max)
- Per-core usage breakdown

### Memory Information
- Total RAM available
- Currently available RAM
- Used RAM and percentage
- Swap space statistics

### Disk Information
- Mount points
- Device names
- File system types
- Total, used, and free space
- Usage percentage for each disk

### Processes
- Process ID (PID)
- Process name
- Memory usage percentage
- CPU number assignment

### Network Information
- Active network interfaces
- IP addresses for each interface
- Network I/O statistics (bytes sent/received, packets)

### System Uptime
- Boot time and date
- System uptime in days, hours, and minutes

## Code Structure

### SystemMonitor Class
Core monitoring functionality that gathers system information:
- `get_cpu_info()` - CPU metrics
- `get_memory_info()` - RAM and swap metrics
- `get_disk_info()` - Disk partition metrics
- `get_top_processes()` - Top memory-consuming processes
- `get_system_uptime()` - System boot and uptime info
- `get_network_info()` - Network interface and I/O stats

### SystemMonitorDisplay Class
Handles formatted display of monitoring information:
- `print_cpu_info()` - Display CPU metrics
- `print_memory_info()` - Display memory metrics
- `print_disk_info()` - Display disk metrics
- `print_top_processes()` - Display process list
- `print_uptime_info()` - Display uptime info
- `print_network_info()` - Display network info
- `bytes_to_human()` - Convert bytes to readable format

## Future Enhancements

- GUI interface (tkinter or PyQt)
- Logging system for data analysis
- Configuration file support
- Alert/warning system for thresholds
- Export data to CSV/JSON formats
- Historical data tracking and graphs
- Customizable refresh rate
- Process filtering and sorting options

## Troubleshooting

### Permission Denied Errors
Some system information may require root privileges. Run with `sudo` if needed:
```bash
sudo python3 system_monitor.py
```

### psutil Import Error
Make sure psutil is installed:
```bash
pip install --upgrade psutil
```

### Screen Clearing Issues on Windows
The tool uses Unix-style `clear` command. For better Windows compatibility, it will automatically use `cls` command.

## License

This project is open source and available for educational and personal use.

## Contributing

Feel free to fork, modify, and improve this project!

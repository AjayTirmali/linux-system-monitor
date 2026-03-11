#!/usr/bin/env python3

import sys
import psutil
from datetime import datetime
from collections import deque
from typing import Dict, List

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QProgressBar, QTableWidget, QTableWidgetItem, QGroupBox,
    QTabWidget, QHeaderView, QScrollArea
)
from PySide6.QtCore import QTimer, Qt, QThread, Signal
from PySide6.QtGui import QFont, QColor
import pyqtgraph as pg

# Configure pyqtgraph for better performance
pg.setConfigOption('background', '#1e1e1e')
pg.setConfigOption('foreground', '#ffffff')


class SystemMonitor:
    """Core system monitoring class (from system_monitor.py)"""
    
    def __init__(self):
        """Initialize the system monitor"""
        self.boot_time = datetime.fromtimestamp(psutil.boot_time())
    
    def get_cpu_info(self) -> Dict:
        """Get CPU usage information"""
        cpu_info = {
            'percent': psutil.cpu_percent(interval=0.1),
            'count_physical': psutil.cpu_count(logical=False),
            'count_logical': psutil.cpu_count(logical=True),
            'freq': psutil.cpu_freq(),
        }
        return cpu_info
    
    def get_memory_info(self) -> Dict:
        """Get memory usage information"""
        memory = psutil.virtual_memory()
        swap = psutil.swap_memory()
        
        memory_info = {
            'total': memory.total,
            'available': memory.available,
            'used': memory.used,
            'percent': memory.percent,
            'swap_total': swap.total,
            'swap_used': swap.used,
            'swap_percent': swap.percent
        }
        return memory_info
    
    def get_disk_info(self) -> Dict:
        """Get disk usage information for all partitions"""
        disk_info = {}
        
        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                disk_info[partition.mountpoint] = {
                    'device': partition.device,
                    'fstype': partition.fstype,
                    'total': usage.total,
                    'used': usage.used,
                    'free': usage.free,
                    'percent': usage.percent
                }
            except PermissionError:
                continue
        
        return disk_info
    
    def get_top_processes(self, n: int = 15) -> List[Dict]:
        """Get top N processes by memory usage"""
        processes = []
        
        try:
            for proc in psutil.process_iter(['pid', 'name', 'memory_percent', 'cpu_percent']):
                try:
                    info = proc.info
                    try:
                        info['cpu_num'] = proc.cpu_num()
                    except (AttributeError, psutil.AccessDenied, TypeError):
                        info['cpu_num'] = -1
                    processes.append(info)
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    pass
            
            # Sort by memory usage and get top N
            processes = sorted(processes, key=lambda x: x['memory_percent'] if x['memory_percent'] else 0, reverse=True)[:n]
        except Exception:
            pass
        
        return processes
    
    def get_system_uptime(self) -> Dict:
        """Get system uptime information"""
        uptime = datetime.now() - self.boot_time
        
        return {
            'boot_time': self.boot_time,
            'uptime_seconds': uptime.total_seconds(),
            'uptime_formatted': f"{uptime.days}d {uptime.seconds // 3600}h {(uptime.seconds // 60) % 60}m"
        }


class CPUGraphWidget(pg.GraphicsLayoutWidget):
    """Custom widget for CPU graph with pyqtgraph"""
    
    def __init__(self):
        super().__init__()
        self.setBackground('#1e1e1e')
        
        # Create plot
        self.plot = self.addPlot(row=0, col=0)
        self.plot.setLabel('left', 'CPU Usage (%)')
        self.plot.setLabel('bottom', 'Time (sec)')
        self.plot.setYRange(0, 100)
        self.plot.getAxis('left').setPen(pg.mkPen(color='#ffffff'))
        self.plot.getAxis('bottom').setPen(pg.mkPen(color='#ffffff'))
        
        # Store data points
        self.max_points = 120  # 2 minutes of data at 1 update per second
        self.cpu_data = deque(maxlen=self.max_points)
        self.time_data = deque(maxlen=self.max_points)
        
        # Create curve
        self.curve = self.plot.plot(
            pen=pg.mkPen(color='#00ff00', width=2),
            fillLevel=0,
            fillBrush=(0, 255, 0, 100)
        )
    
    def update_cpu_data(self, cpu_percent: float):
        """Update CPU data and graph"""
        self.cpu_data.append(cpu_percent)
        if len(self.time_data) > 0:
            self.time_data.append(self.time_data[-1] + 1)
        else:
            self.time_data.append(0)
        
        self.curve.setData(list(self.time_data), list(self.cpu_data))


class MonitoringWindow(QMainWindow):
    """Main monitoring window"""
    
    def __init__(self):
        super().__init__()
        
        self.monitor = SystemMonitor()
        self.setWindowTitle("System Monitor - Modern Dashboard")
        self.setGeometry(100, 100, 1400, 1000)
        
        # Create scroll area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("""
            QScrollArea {
                background-color: #1e1e1e;
                border: none;
            }
            QScrollBar:vertical {
                border: none;
                background-color: #2d2d2d;
                width: 12px;
                margin: 0px 0px 0px 0px;
            }
            QScrollBar::handle:vertical {
                background-color: #00ff00;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #00dd00;
            }
            QScrollBar::add-line:vertical {
                border: none;
                background: none;
            }
            QScrollBar::sub-line:vertical {
                border: none;
                background: none;
            }
            QScrollBar:horizontal {
                border: none;
                background-color: #2d2d2d;
                height: 12px;
                margin: 0px 0px 0px 0px;
            }
            QScrollBar::handle:horizontal {
                background-color: #00ff00;
                border-radius: 6px;
                min-width: 20px;
            }
            QScrollBar::handle:horizontal:hover {
                background-color: #00dd00;
            }
            QScrollBar::add-line:horizontal {
                border: none;
                background: none;
            }
            QScrollBar::sub-line:horizontal {
                border: none;
                background: none;
            }
        """)
        
        # Create container widget for scroll area
        container = QWidget()
        container.setStyleSheet("background-color: #1e1e1e;")
        scroll_area.setWidget(container)
        
        # Create main layout
        main_layout = QVBoxLayout(container)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)
        
        # Top section - Overview stats
        self.create_overview_section(main_layout)
        
        # Middle section - Graphs and indicators
        middle_layout = QHBoxLayout()
        middle_layout.setSpacing(10)
        
        # CPU Graph (left side)
        self.create_cpu_graph_section(middle_layout)
        
        # Right side - RAM and Disk
        right_layout = QVBoxLayout()
        self.create_ram_section(right_layout)
        self.create_disk_section(right_layout)
        right_layout.addStretch()  # Push sections to top
        middle_layout.addLayout(right_layout, 1)
        
        main_layout.addLayout(middle_layout, 1)
        
        # Bottom section - Process table
        self.create_process_section(main_layout)
        
        # Set the scroll area as central widget
        self.setCentralWidget(scroll_area)
        
        # Set up update timer
        self.update_timer = QTimer()
        self.update_timer.timeout.connect(self.update_all)
        self.update_timer.start(1000)  # Update every second
        
        # Apply styling
        self.setStyleSheet(self.get_stylesheet())
    
    def create_overview_section(self, layout):
        """Create top overview section with key metrics"""
        overview_group = QGroupBox("System Overview")
        overview_layout = QHBoxLayout(overview_group)
        
        # CPU Label
        self.cpu_label = QLabel("CPU: 0%")
        self.cpu_label.setFont(QFont("Arial", 12, QFont.Bold))
        overview_layout.addWidget(self.cpu_label)
        
        # Memory Label
        self.memory_label = QLabel("RAM: 0 GB / 0 GB")
        self.memory_label.setFont(QFont("Arial", 12, QFont.Bold))
        overview_layout.addWidget(self.memory_label)
        
        # Uptime Label
        self.uptime_label = QLabel("Uptime: 0d 0h 0m")
        self.uptime_label.setFont(QFont("Arial", 12, QFont.Bold))
        overview_layout.addWidget(self.uptime_label)
        
        overview_layout.addStretch()
        layout.addWidget(overview_group)
    
    def create_cpu_graph_section(self, layout):
        """Create CPU graph section"""
        cpu_group = QGroupBox("CPU Usage (Real-time)")
        cpu_layout = QVBoxLayout(cpu_group)
        
        # Create CPU graph widget
        self.cpu_graph = CPUGraphWidget()
        self.cpu_graph.setMinimumHeight(200)
        self.cpu_graph.setMaximumHeight(300)
        cpu_layout.addWidget(self.cpu_graph)
        
        # CPU frequency info
        self.cpu_freq_label = QLabel("Frequency: 0 MHz")
        self.cpu_freq_label.setStyleSheet("color: #00ff00;")
        cpu_layout.addWidget(self.cpu_freq_label)
        
        layout.addWidget(cpu_group, 1)
    
    def create_ram_section(self, layout):
        """Create RAM usage section"""
        ram_group = QGroupBox("Memory Usage")
        ram_group.setMaximumHeight(180)
        ram_layout = QVBoxLayout(ram_group)
        ram_layout.setSpacing(8)
        
        # RAM progress bar
        self.ram_progress = QProgressBar()
        self.ram_progress.setStyleSheet(self.get_progress_bar_stylesheet("#00aa00", "#ff0000"))
        self.ram_progress.setValue(0)
        ram_layout.addWidget(QLabel("RAM"))
        ram_layout.addWidget(self.ram_progress)
        
        # RAM info label
        self.ram_info_label = QLabel("0 GB / 0 GB")
        self.ram_info_label.setStyleSheet("color: #00ff00;")
        ram_layout.addWidget(self.ram_info_label)
        
        # Swap progress bar
        self.swap_progress = QProgressBar()
        self.swap_progress.setStyleSheet(self.get_progress_bar_stylesheet("#0099ff", "#ff6600"))
        self.swap_progress.setValue(0)
        ram_layout.addWidget(QLabel("Swap"))
        ram_layout.addWidget(self.swap_progress)
        
        # Swap info label
        self.swap_info_label = QLabel("0 GB / 0 GB")
        self.swap_info_label.setStyleSheet("color: #00ff00;")
        ram_layout.addWidget(self.swap_info_label)
        
        layout.addWidget(ram_group)
    
    def create_disk_section(self, layout):
        """Create disk usage section"""
        disk_group = QGroupBox("Disk Usage")
        disk_group.setMaximumHeight(200)
        disk_layout = QVBoxLayout(disk_group)
        disk_layout.setSpacing(5)
        
        self.disk_widgets = {}
        self.disk_labels = {}
        
        # Create a scrollable area for disk items
        disk_scroll_area = QScrollArea()
        disk_scroll_area.setWidgetResizable(True)
        disk_scroll_area.setMaximumHeight(160)
        disk_scroll_area.setStyleSheet("""
            QScrollArea {
                background-color: #2d2d2d;
                border: none;
            }
            QScrollBar:vertical {
                border: none;
                background-color: #1e1e1e;
                width: 10px;
            }
            QScrollBar::handle:vertical {
                background-color: #00ff00;
                border-radius: 5px;
                min-height: 20px;
            }
        """)
        
        disk_container = QWidget()
        disk_container.setStyleSheet("background-color: #2d2d2d;")
        self.disk_container_layout = QVBoxLayout(disk_container)
        self.disk_container_layout.setContentsMargins(5, 5, 5, 5)
        self.disk_container_layout.setSpacing(3)
        
        disk_scroll_area.setWidget(disk_container)
        disk_layout.addWidget(disk_scroll_area)
        
        layout.addWidget(disk_group, 0)
    
    def create_process_section(self, layout):
        """Create process table section"""
        process_group = QGroupBox("Top Processes (by Memory)")
        process_layout = QVBoxLayout(process_group)
        
        # Create table widget
        self.process_table = QTableWidget()
        self.process_table.setColumnCount(4)
        self.process_table.setHorizontalHeaderLabels(["PID", "Process Name", "Memory %", "CPU %"])
        self.process_table.setMinimumHeight(200)
        self.process_table.setMaximumHeight(350)
        
        # Style header
        header = self.process_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        
        # Add alternating row colors
        self.process_table.setAlternatingRowColors(True)
        
        process_layout.addWidget(self.process_table)
        layout.addWidget(process_group, 1)
    
    def update_all(self):
        """Update all monitoring data"""
        # Get system info
        cpu_info = self.monitor.get_cpu_info()
        memory_info = self.monitor.get_memory_info()
        disk_info = self.monitor.get_disk_info()
        processes = self.monitor.get_top_processes(15)
        uptime_info = self.monitor.get_system_uptime()
        
        # Update overview
        self.update_overview(cpu_info, memory_info, uptime_info)
        
        # Update CPU graph
        self.cpu_graph.update_cpu_data(cpu_info['percent'])
        cpu_freq = cpu_info['freq'].current if cpu_info['freq'] else 0
        self.cpu_freq_label.setText(f"Frequency: {cpu_freq:.0f} MHz | Cores: {cpu_info['count_logical']}")
        
        # Update RAM
        self.update_ram(memory_info)
        
        # Update Disk
        self.update_disk(disk_info)
        
        # Update process table
        self.update_process_table(processes)
    
    def update_overview(self, cpu_info: Dict, memory_info: Dict, uptime_info: Dict):
        """Update overview labels"""
        cpu_percent = cpu_info['percent']
        self.cpu_label.setText(f"CPU: {cpu_percent:.1f}%")
        
        used_gb = memory_info['used'] / (1024**3)
        total_gb = memory_info['total'] / (1024**3)
        self.memory_label.setText(f"RAM: {used_gb:.2f} GB / {total_gb:.2f} GB ({memory_info['percent']:.1f}%)")
        
        self.uptime_label.setText(f"Uptime: {uptime_info['uptime_formatted']}")
    
    def update_ram(self, memory_info: Dict):
        """Update RAM and swap displays"""
        # RAM progress
        self.ram_progress.setValue(int(memory_info['percent']))
        used_gb = memory_info['used'] / (1024**3)
        total_gb = memory_info['total'] / (1024**3)
        self.ram_info_label.setText(f"{used_gb:.2f} GB / {total_gb:.2f} GB ({memory_info['percent']:.1f}%)")
        
        # Swap progress
        self.swap_progress.setValue(int(memory_info['swap_percent']))
        swap_used_gb = memory_info['swap_used'] / (1024**3)
        swap_total_gb = memory_info['swap_total'] / (1024**3)
        self.swap_info_label.setText(f"{swap_used_gb:.2f} GB / {swap_total_gb:.2f} GB ({memory_info['swap_percent']:.1f}%)")
    
    def update_disk(self, disk_info: Dict):
        """Update disk displays"""
        # Clear old disk widgets
        for widget in self.disk_widgets.values():
            widget.setParent(None)
        
        self.disk_widgets.clear()
        self.disk_labels.clear()
        
        # Add disk widgets for each partition
        for mountpoint, info in sorted(disk_info.items()):
            # Create progress bar
            progress = QProgressBar()
            progress.setMaximumHeight(25)
            progress.setValue(int(info['percent']))
            progress.setStyleSheet(self.get_progress_bar_stylesheet("#0099ff", "#ff3300"))
            
            # Create label
            label = QLabel(f"{mountpoint}: {info['used'] / (1024**3):.1f} GB / {info['total'] / (1024**3):.1f} GB")
            label.setStyleSheet("color: #00ff00; font-size: 9px;")
            
            self.disk_widgets[mountpoint] = progress
            self.disk_labels[mountpoint] = label
            
            self.disk_container_layout.addWidget(label)
            self.disk_container_layout.addWidget(progress)
    
    def update_process_table(self, processes: List[Dict]):
        """Update process table"""
        self.process_table.setRowCount(len(processes))
        
        for row, proc in enumerate(processes):
            # PID
            pid_item = QTableWidgetItem(str(proc['pid']))
            self.process_table.setItem(row, 0, pid_item)
            
            # Process name
            name_item = QTableWidgetItem(proc['name'][:50])
            self.process_table.setItem(row, 1, name_item)
            
            # Memory %
            mem_percent = proc['memory_percent'] if proc['memory_percent'] else 0.0
            mem_item = QTableWidgetItem(f"{mem_percent:.2f}%")
            mem_item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            
            # Color code memory usage
            if mem_percent > 10:
                mem_item.setForeground(QColor("#ff0000"))
            elif mem_percent > 5:
                mem_item.setForeground(QColor("#ffaa00"))
            else:
                mem_item.setForeground(QColor("#00ff00"))
            
            self.process_table.setItem(row, 2, mem_item)
            
            # CPU %
            cpu_percent = proc.get('cpu_percent', 0.0)
            if cpu_percent is None:
                cpu_percent = 0.0
            cpu_item = QTableWidgetItem(f"{cpu_percent:.2f}%")
            cpu_item.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            
            # Color code CPU usage
            if cpu_percent > 10:
                cpu_item.setForeground(QColor("#ff0000"))
            elif cpu_percent > 5:
                cpu_item.setForeground(QColor("#ffaa00"))
            else:
                cpu_item.setForeground(QColor("#00ff00"))
            
            self.process_table.setItem(row, 3, cpu_item)
    
    def get_stylesheet(self) -> str:
        """Get application stylesheet"""
        return """
        QMainWindow {
            background-color: #1e1e1e;
            color: #ffffff;
        }
        
        QGroupBox {
            color: #00ff00;
            border: 2px solid #00ff00;
            border-radius: 5px;
            margin-top: 10px;
            padding-top: 10px;
            font-weight: bold;
        }
        
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 3px 0 3px;
        }
        
        QLabel {
            color: #ffffff;
        }
        
        QTableWidget {
            background-color: #2d2d2d;
            alternate-background-color: #1e1e1e;
            color: #ffffff;
            border: 1px solid #00ff00;
            gridline-color: #444444;
        }
        
        QTableWidget::item {
            padding: 5px;
        }
        
        QHeaderView::section {
            background-color: #0a6b0a;
            color: #ffffff;
            padding: 5px;
            border: 1px solid #00ff00;
            font-weight: bold;
        }
        
        QProgressBar {
            border: 2px solid #00ff00;
            border-radius: 5px;
            text-align: center;
            color: #ffffff;
            background-color: #2d2d2d;
        }
        
        QProgressBar::chunk {
            background-color: #00ff00;
        }
        """
    
    def get_progress_bar_stylesheet(self, color1: str, color2: str) -> str:
        """Get progress bar stylesheet with custom colors"""
        return f"""
        QProgressBar {{
            border: 2px solid {color1};
            border-radius: 5px;
            text-align: center;
            color: #ffffff;
            background-color: #2d2d2d;
        }}
        
        QProgressBar::chunk {{
            background-color: {color1};
        }}
        """
    
    def closeEvent(self, event):
        """Handle window close event"""
        self.update_timer.stop()
        event.accept()


def main():
    """Main application entry point"""
    app = QApplication(sys.argv)
    
    window = MonitoringWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

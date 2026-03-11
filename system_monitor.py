#!/usr/bin/env python3
"""
Linux System Monitoring Tool
Monitors CPU, RAM, Disk usage, and running processes
"""

import psutil
import time
from datetime import datetime
from typing import List, Dict, Tuple


class SystemMonitor:
    """Core system monitoring class"""
    
    def __init__(self):
        """Initialize the system monitor"""
        self.boot_time = datetime.fromtimestamp(psutil.boot_time())
    
    def get_cpu_info(self) -> Dict:
        """Get CPU usage information"""
        cpu_info = {
            'percent': psutil.cpu_percent(interval=1),
            'count_physical': psutil.cpu_count(logical=False),
            'count_logical': psutil.cpu_count(logical=True),
            'freq': psutil.cpu_freq(),
            'per_cpu': psutil.cpu_percent(interval=1, percpu=True)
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
    
    def get_top_processes(self, n: int = 10) -> List[Dict]:
        """Get top N processes by memory usage"""
        processes = []
        
        try:
            # Use only cross-platform attributes
            for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
                try:
                    info = proc.info
                    # Try to get CPU number, but handle cross-platform differences
                    try:
                        info['cpu_num'] = proc.cpu_num()
                    except (AttributeError, psutil.AccessDenied, TypeError):
                        info['cpu_num'] = -1
                    processes.append(info)
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    pass
            
            # Sort by memory usage and get top N
            processes = sorted(processes, key=lambda x: x['memory_percent'] if x['memory_percent'] else 0, reverse=True)[:n]
        except Exception as e:
            # Silent fail - just return empty list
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
    
    def get_network_info(self) -> Dict:
        """Get network interface information"""
        network_info = {}
        
        for interface, addrs in psutil.net_if_addrs().items():
            network_info[interface] = {
                'addresses': [addr.address for addr in addrs]
            }
        
        net_io = psutil.net_io_counters()
        network_info['io_stats'] = {
            'bytes_sent': net_io.bytes_sent,
            'bytes_recv': net_io.bytes_recv,
            'packets_sent': net_io.packets_sent,
            'packets_recv': net_io.packets_recv,
            'errors_in': net_io.errin,
            'errors_out': net_io.errout
        }
        
        return network_info


class SystemMonitorDisplay:
    """Display system monitoring information"""
    
    @staticmethod
    def bytes_to_human(bytes_value: float) -> str:
        """Convert bytes to human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.2f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.2f} PB"
    
    @staticmethod
    def print_separator(char: str = "=", width: int = 80):
        """Print a separator line"""
        print(char * width)
    
    @staticmethod
    def print_cpu_info(cpu_info: Dict):
        """Display CPU information"""
        print("\n" + "=" * 80)
        print("CPU INFORMATION".center(80))
        print("=" * 80)
        
        print(f"CPU Usage: {cpu_info['percent']:.2f}%")
        print(f"Physical Cores: {cpu_info['count_physical']}")
        print(f"Logical Cores: {cpu_info['count_logical']}")
        
        if cpu_info['freq']:
            print(f"Current Frequency: {cpu_info['freq'].current:.2f} MHz")
            print(f"Min Frequency: {cpu_info['freq'].min:.2f} MHz")
            print(f"Max Frequency: {cpu_info['freq'].max:.2f} MHz")
        
        print("\nPer-CPU Usage:")
        for i, percent in enumerate(cpu_info['per_cpu']):
            print(f"  CPU {i}: {percent:.2f}%")
    
    @staticmethod
    def print_memory_info(memory_info: Dict):
        """Display memory information"""
        print("\n" + "=" * 80)
        print("MEMORY INFORMATION".center(80))
        print("=" * 80)
        
        display = SystemMonitorDisplay
        
        print(f"Total RAM: {display.bytes_to_human(memory_info['total'])}")
        print(f"Available RAM: {display.bytes_to_human(memory_info['available'])}")
        print(f"Used RAM: {display.bytes_to_human(memory_info['used'])}")
        print(f"Memory Usage: {memory_info['percent']:.2f}%")
        
        print(f"\nTotal Swap: {display.bytes_to_human(memory_info['swap_total'])}")
        print(f"Used Swap: {display.bytes_to_human(memory_info['swap_used'])}")
        print(f"Swap Usage: {memory_info['swap_percent']:.2f}%")
    
    @staticmethod
    def print_disk_info(disk_info: Dict):
        """Display disk information"""
        print("\n" + "=" * 80)
        print("DISK INFORMATION".center(80))
        print("=" * 80)
        
        display = SystemMonitorDisplay
        
        for mountpoint, info in disk_info.items():
            print(f"\nMount Point: {mountpoint}")
            print(f"  Device: {info['device']}")
            print(f"  File System: {info['fstype']}")
            print(f"  Total: {display.bytes_to_human(info['total'])}")
            print(f"  Used: {display.bytes_to_human(info['used'])}")
            print(f"  Free: {display.bytes_to_human(info['free'])}")
            print(f"  Usage: {info['percent']:.2f}%")
    
    @staticmethod
    def print_top_processes(processes: List[Dict]):
        """Display top processes"""
        print("\n" + "=" * 80)
        print("TOP 10 PROCESSES (by Memory Usage)".center(80))
        print("=" * 80)
        
        if not processes:
            print("No process information available")
            return
        
        print(f"{'PID':<10} {'Name':<30} {'Memory %':<15} {'CPU':<10}")
        print("-" * 80)
        
        for proc in processes:
            name = proc['name'][:29] if proc['name'] else "N/A"
            memory_percent = proc['memory_percent'] if proc['memory_percent'] is not None else 0.0
            cpu_num = proc.get('cpu_num', -1)
            if cpu_num is None:
                cpu_num = -1
            
            print(f"{proc['pid']:<10} {name:<30} {memory_percent:<15.2f} {cpu_num:<10}")
    
    @staticmethod
    def print_uptime_info(uptime_info: Dict):
        """Display system uptime information"""
        print("\n" + "=" * 80)
        print("SYSTEM UPTIME".center(80))
        print("=" * 80)
        
        print(f"Boot Time: {uptime_info['boot_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Uptime: {uptime_info['uptime_formatted']}")
    
    @staticmethod
    def print_network_info(network_info: Dict):
        """Display network information"""
        print("\n" + "=" * 80)
        print("NETWORK INFORMATION".center(80))
        print("=" * 80)
        
        print("\nNetwork Interfaces:")
        for interface, info in network_info.items():
            if interface == 'io_stats':
                continue
            print(f"\n  {interface}:")
            for addr in info['addresses']:
                print(f"    - {addr}")
        
        io_stats = network_info.get('io_stats', {})
        display = SystemMonitorDisplay
        
        print(f"\nNetwork I/O Statistics:")
        print(f"  Bytes Sent: {display.bytes_to_human(io_stats.get('bytes_sent', 0))}")
        print(f"  Bytes Received: {display.bytes_to_human(io_stats.get('bytes_recv', 0))}")
        print(f"  Packets Sent: {io_stats.get('packets_sent', 0):,}")
        print(f"  Packets Received: {io_stats.get('packets_recv', 0):,}")


def main():
    """Main function to display system monitoring information"""
    monitor = SystemMonitor()
    display = SystemMonitorDisplay()
    
    try:
        while True:
            # Print timestamp
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            print(f"\n\nSystem Monitoring Tool - {timestamp}\n")
            
            # Gather all information
            cpu_info = monitor.get_cpu_info()
            memory_info = monitor.get_memory_info()
            disk_info = monitor.get_disk_info()
            processes = monitor.get_top_processes(10)
            uptime_info = monitor.get_system_uptime()
            network_info = monitor.get_network_info()
            
            # Display all information
            display.print_cpu_info(cpu_info)
            display.print_memory_info(memory_info)
            display.print_disk_info(disk_info)
            display.print_uptime_info(uptime_info)
            display.print_network_info(network_info)
            display.print_top_processes(processes)
            
            print("\n" + "=" * 80)
            print("Press Ctrl+C to exit | Refreshing every 5 seconds...")
            print("=" * 80)
            
            time.sleep(5)
    
    except KeyboardInterrupt:
        print("\n\nMonitoring stopped. Exiting...")
        exit(0)


if __name__ == "__main__":
    main()


import psutil
from utils.logger import log

def get_system_stats():
    """Get CPU, RAM, and Disk usage."""
    try:
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        battery = psutil.sensors_battery()
        battery_status = "Unknown"
        if battery:
            battery_status = f"{battery.percent}% ({'Plugged in' if battery.power_plugged else 'On Battery'})"

        stats = {
            "cpu": f"{cpu}%",
            "ram_used": f"{memory.used / (1024**3):.2f} GB",
            "ram_total": f"{memory.total / (1024**3):.2f} GB",
            "ram_percent": f"{memory.percent}%",
            "disk_free": f"{disk.free / (1024**3):.2f} GB",
            "battery": battery_status
        }
        return stats
    except Exception as e:
        log.error(f"Error getting system stats: {e}")
        return {}

def get_running_processes_summary():
    """Returns a summary of running processes."""
    # Just a count and top 5 by memory for now
    procs = []
    for p in psutil.process_iter(['name', 'memory_info']):
        try:
            procs.append(p.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
            
    procs.sort(key=lambda p: p['memory_info'].rss, reverse=True)
    
    summary = f"Total Processes: {len(procs)}\nTop Memory Hogs:\n"
    for p in procs[:5]:
        mem_mb = p['memory_info'].rss / (1024 * 1024)
        summary += f"- {p['name']}: {mem_mb:.1f} MB\n"
        
    return summary

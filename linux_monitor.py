import psutil
import time
import os

# Try to read CPU temperature (Linux specific)
def get_cpu_temp():
    try:
        temps = psutil.sensors_temperatures()
        for name, entries in temps.items():
            for entry in entries:
                if entry.current:
                    return f"{entry.current}°C"
    except Exception:
        pass
    return "N/A"


def get_gpu_temp():
    try:
        import subprocess
        output = subprocess.check_output([
            "nvidia-smi",
            "--query-gpu=temperature.gpu",
            "--format=csv,noheader,nounits"
        ])
        return output.decode().strip() + "°C"
    except Exception:
        return "N/A"


def monitor():
    while True:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent

        cpu_temp = get_cpu_temp()
        gpu_temp = get_gpu_temp()

        os.system('clear')
        print("=== Linux System Monitor ===")
        print(f"CPU Usage: {cpu}%")
        print(f"RAM Usage: {ram}%")
        print(f"Disk Usage: {disk}%")
        print(f"CPU Temp: {cpu_temp}")
        print(f"GPU Temp: {gpu_temp}")

        time.sleep(2)


if __name__ == "__main__":
    monitor()

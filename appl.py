import platform
import datetime
import os

def gather_info():
    return {
        "hostname": platform.node(),
        "system": platform.system(),
        "python": platform.python_version(),
        "time": datetime.datetime.now().isoformat(),
        "app_version": os.environ.get("APP_VERSION", "dev"),
    }

def main():
    print("=== System Info Report ===")
    for key, value in gather_info().items():
        print(f"{key:>12}: {value}")

if __name__ == "__main__":
    main()

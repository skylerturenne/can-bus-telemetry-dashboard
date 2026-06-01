import csv
import subprocess
import time
from datetime import datetime
from pathlib import Path

TRIP_DIR = Path("python/trips")
TRIP_DIR.mkdir(exist_ok=True)

trip_file = TRIP_DIR / f"trip_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

data = {
    "rpm": 0,
    "speed": 0,
    "throttle": 0,
    "coolant": 0
}

can_map = {
    "100": "rpm",
    "101": "speed",
    "102": "throttle",
    "103": "coolant"
}

with open(trip_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["time", "rpm", "speed", "throttle", "coolant"])

    process = subprocess.Popen(
        ["./can_simulator.exe"],
        stdout=subprocess.PIPE,
        text=True
    )

    for line in process.stdout:
        can_id, value = line.strip().split(",")

        if can_id in can_map:
            signal = can_map[can_id]
            data[signal] = int(value)

        print("\033c", end="")
        print("CAN Bus Vehicle Telemetry Dashboard")
        print("-----------------------------------")
        print(f"RPM:           {data['rpm']}")
        print(f"Speed:         {data['speed']} mph")
        print(f"Throttle:      {data['throttle']}%")
        print(f"Coolant Temp:  {data['coolant']} °F")

        writer.writerow([
            time.time(),
            data["rpm"],
            data["speed"],
            data["throttle"],
            data["coolant"]
        ])
        f.flush()
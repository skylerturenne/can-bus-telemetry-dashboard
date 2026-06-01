import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

trip_files = sorted(Path("python/trips").glob("*.csv"))

if not trip_files:
    raise FileNotFoundError("No trip files found.")

latest_trip = trip_files[-1]
df = pd.read_csv(latest_trip)

df["seconds"] = df["time"] - df["time"].iloc[0]

plt.plot(df["seconds"], df["rpm"])
plt.xlabel("Time Seconds")
plt.ylabel("RPM")
plt.title("RPM Over Time")
plt.savefig("python/trips/rpm_graph.png")
plt.show()

plt.plot(df["seconds"], df["speed"])
plt.xlabel("Time Seconds")
plt.ylabel("Speed MPH")
plt.title("Speed Over Time")
plt.savefig("python/trips/speed_graph.png")
plt.show()

plt.plot(df["seconds"], df["throttle"])
plt.xlabel("Time Seconds")
plt.ylabel("Throttle %")
plt.title("Throttle Position Over Time")
plt.savefig("python/trips/throttle_graph.png")
plt.show()

plt.plot(df["seconds"], df["coolant"])
plt.xlabel("Time Seconds")
plt.ylabel("Coolant Temp °F")
plt.title("Coolant Temperature Over Time")
plt.savefig("python/trips/coolant_graph.png")
plt.show()
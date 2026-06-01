# CAN Bus Vehicle Telemetry Dashboard

A beginner automotive software project that simulates CAN bus vehicle data, displays live telemetry, logs trip data, and generates performance graphs.

## Features

- Simulated CAN bus messages using C++
- Live Python telemetry dashboard
- Displays RPM, speed, throttle position, and coolant temperature
- Logs trip data to CSV
- Generates performance graphs using Python

## Tech Stack

- C++
- Python
- Pandas
- Matplotlib
- MSYS2 UCRT64
- Git

## How It Works

The C++ program acts like a fake car. It continuously prints simulated CAN-style messages.

Example:

```txt
100,3200
101,45
102,38
103,190
```

The Python dashboard reads those messages, converts the CAN IDs into vehicle signals, displays the live values, and saves the trip to a CSV file.

The graph script reads the CSV file and creates graphs for RPM, speed, throttle, and coolant temperature.

## CAN ID Map

| CAN ID | Signal |
|---|---|
| 100 | RPM |
| 101 | Speed |
| 102 | Throttle Position |
| 103 | Coolant Temperature |

## Run Instructions

Compile the C++ simulator:

```bash
g++ cpp/can_simulator.cpp -o can_simulator.exe
```

Run the dashboard:

```bash
python python/dashboard.py
```

Generate graphs:

```bash
python python/graphs.py
```

## Project Purpose

This project introduces automotive communication systems, telemetry logging, CSV logging, and vehicle data visualization.
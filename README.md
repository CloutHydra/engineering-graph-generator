# Engineering Graph Generator

A Python engineering tool that reads telemetry data from a CSV file and generates plots for voltage, current, and temperature over time.

## Features

- Reads telemetry data from CSV
- Generates Voltage vs Time plot
- Generates Current vs Time plot
- Generates Temperature vs Time plot
- Saves each graph as a PNG image
- Uses Matplotlib for visualization

## Project Structure

```text
engineering-graph-generator/
├── main.py
├── reader.py
├── plotter.py
├── telemetry.csv
├── voltage_vs_time.png
├── current_vs_time.png
├── temperature_vs_time.png
├── requirements.txt
├── README.md
└── .gitignore

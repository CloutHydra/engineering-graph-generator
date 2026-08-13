import matplotlib.pyplot as plt


def plot_voltage(records):
    timestamps = []
    voltages = []

    for record in records:
        timestamps.append(record["timestamp"])
        voltages.append(record["voltage"])

    plt.plot(timestamps, voltages)

    plt.xlabel("Time")
    plt.ylabel("Voltage (V)")
    plt.title("Voltage vs Time")

    plt.savefig("voltage_vs_time.png")
    plt.show()


def plot_current(records):
    timestamps = []
    currents = []

    for record in records:
        timestamps.append(record["timestamp"])
        currents.append(record["current"])

    plt.plot(timestamps, currents)

    plt.xlabel("Time")
    plt.ylabel("Current (A)")
    plt.title("Current vs Time")

    plt.savefig("current_vs_time.png")
    plt.show()


def plot_temperature(records):
    timestamps = []
    temperatures = []

    for record in records:
        timestamps.append(record["timestamp"])
        temperatures.append(record["temperature"])

    plt.plot(timestamps, temperatures)

    plt.xlabel("Time")
    plt.ylabel("Temperature (°C)")
    plt.title("Temperature vs Time")

    plt.savefig("temperature_vs_time.png")
    plt.show()
from reader import read_telemetry
from plotter import plot_voltage
from plotter import plot_current
from plotter import plot_temperature

records = read_telemetry("telemetry.csv")
plot_voltage(records)
plot_current(records)
plot_temperature(records)

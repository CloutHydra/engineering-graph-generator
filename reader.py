import csv


def read_telemetry(filename):
    records = []

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            record = {
                "timestamp": int(row["timestamp"]),
                "voltage": float(row["voltage"]),
                "current": float(row["current"]),
                "temperature": float(row["temperature"])
            }

            records.append(record)

    return records
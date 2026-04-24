python - <<EOF
import random
import time

roads = ["Road A", "Road B", "Road C"]

def simulate_traffic():
    traffic_data = {}
    for road in roads:
        traffic_data[road] = random.randint(0, 100)
    return traffic_data

def show_traffic(traffic_data):
    print("\nCurrent Traffic Status:")
    for road, cars in traffic_data.items():
        if cars > 70:
            status = "High"
            signal = 60
        elif cars > 40:
            status = "Moderate"
            signal = 40
        else:
            status = "Low"
            signal = 20

        print(f"{road}: {cars} cars - {status} Traffic - Suggested Green Signal: {signal} sec")

print("=== Traffic Monitoring System ===")

try:
    while True:
        data = simulate_traffic()
        show_traffic(data)
        time.sleep(3)
except KeyboardInterrupt:
    print("\nMonitoring stopped.")
EOF
import math

station_name = "Kathmandu Weather Station"  # global variable

temperatures = [18.4, 22.1, 15.7, 29.3, 11.8, 25.6, 19.2]

def get_average(temps):
    return sum(temps) / len(temps)

def get_deviation(temps):
    mean = get_average(temps)  # local variable
    variance = sum((t - mean) ** 2 for t in temps) / len(temps)
    return math.sqrt(variance)

    # Trying to access 'mean' outside this function would cause:
    # NameError: name 'mean' is not defined
    # Because 'mean' is a local variable — it only exists inside get_deviation()

def get_summary(temps):
    print(f"Station: {station_name}")
    print(f"Min Temp    : {min(temps)} °C")
    print(f"Max Temp    : {max(temps)} °C")
    print(f"Average     : {get_average(temps):.2f} °C")
    print(f"Std Dev     : {get_deviation(temps):.2f} °C")

get_summary(temperatures)

# Demonstrating NameError for local variable 'mean':
try:
    print(mean)
except NameError as e:
    print(f"\nNameError: {e}")
    print("Reason: 'mean' is a local variable inside get_deviation() and cannot be accessed outside it.")
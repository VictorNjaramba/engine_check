def check_engine_temperature(temp):
    if temp < 70:
        return "Engine temperature is LOW — allow the car to warm up."
    elif 70 <= temp <= 100:
        return "Engine temperature is NORMAL."
    else:
        return "Engine temperature is HIGH — stop the car and check the cooling system."
def check_oil_level(oil):
    if oil < 2:
        return "Oil level is LOW — add more engine oil."
    elif 2 <= oil <= 4:
        return "Oil level is GOOD."
    else:
        return "Oil level is TOO HIGH — reduce to recommended level."
def check_battery_voltage(voltage):
    if voltage < 12:
        return "Battery voltage is LOW — check your battery or alternator."
    elif 12 <= voltage <= 14.5:
        return "Battery voltage is NORMAL."
    else:
        return "Battery voltage is TOO HIGH — possible charging system issue."
def main():
    print("=== Car Engine Status Checker ===\n")
    try:
        temp = float(input("Enter engine temperature (°C): "))
        oil = float(input("Enter oil level (in liters): "))
        voltage = float(input("Enter battery voltage (in volts): "))
    except ValueError:
        print("\nInvalid input.Please enter numeric values.")
        return
    print("\n--- AI Feedback ---")
    print(f"Engine Temperature:{check_engine_temperature(temp)}")
    print(f"Oil Level:{check_oil_level(oil)}")
    print(f"Battery Voltage:{check_battery_voltage(voltage)}")
    print("\nEngine check complete. Drive safely!")
if __name__ == "__main__":
    main()
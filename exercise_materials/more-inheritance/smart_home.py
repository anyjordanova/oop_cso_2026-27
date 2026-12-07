import random

from devices import SmartDevice, SmartLight, Thermostat

SMART_DEVICES = ["SmartDevice", "SmartLight", "Thermostat"]


def generate_random_device_id() -> str:
    """
    Generate a random device ID
    Returns: Random device ID
    """
    return f"DEV_{random.randint(1000, 9999)}"


def generate_random_brightness() -> int:
    """
    Generate a random brightness level
    Returns: Random brightness level
    """
    return random.randint(1, 10)


def generate_random_temperature() -> float:
    """
    Generate a random temperature
    Returns: Random temperature
    """
    return round(random.uniform(16.0, 32.0))


def generate_random_device() -> SmartDevice | None:
    """
    Generate a random smart device
    Returns: Random smart device
    """
    random_id = generate_random_device_id()
    random_brightness = generate_random_brightness()
    random_temperature = generate_random_temperature()
    locations = ["Living Room", "Bedroom", "Kitchen", "Bathroom"]
    power_on = random.choice([True, False])

    # Generate random type of smart device
    random_device = SMART_DEVICES[random.randint(0, len(SMART_DEVICES) - 1)]

    match random_device:
        case "SmartLight":
            return SmartLight(random_id, locations[random.randint(0, len(locations) - 1)], power_on, random_brightness)
        case "Thermostat":
            return Thermostat(random_id, locations[random.randint(0, len(locations) - 1)], power_on, random_temperature)
        case "SmartDevice":
            return SmartDevice(random_id, locations[random.randint(0, len(locations) - 1)], power_on)

    return None


# Display all generated devices
def display_devices(devices_list):
    """
    Display all generated smart devices
    Args:
        devices_list: List of smart devices
    """
    print("\nGenerated Smart Devices:")
    for d in devices_list:
        print(d)


def toggle_brightness(devices_list):
    """
    Toggle brightness for all SmartLight devices
    Args:
        devices_list: List of smart devices
    """
    for d in devices_list:
        if isinstance(d, SmartLight):
            current_brightness = d.get_brightness()

            if current_brightness < 5:
                while d.get_brightness() < 5:
                    d.brighten()
            else:
                while d.get_brightness() > 5:
                    d.dim()

            print(d)


def count_thermostats(devices_list):
    """
    Count the number of Thermostat devices
    Args:
        devices_list: List of smart devices
    Returns:
        Count of Thermostat devices
    """
    count = sum(1 for d in devices_list if isinstance(d, Thermostat))
    print(f"\nNumber of Thermostat devices: {count}")

def find_highest_thermostat_temp(devices_list:list[SmartDevice]) -> float | None:
    """
    Find the highest target temperature among all Thermostat devices
    Args:
        devices_list: List of smart devices

    Returns: 
        Highest target temperature among Thermostat devices, or None if no Thermostat devices are found

    """
    highest_temp = Thermostat.get_min_temperature() -1
    
    for d in devices_list:
        if isinstance(d, Thermostat):
            temp = d.get_target_temperature()
            if temp > highest_temp:
                highest_temp = temp
    
    if highest_temp == Thermostat.get_min_temperature() -1:
        return None
    else:
        return highest_temp

# MAIN PROGRAM  
no_of_devices = int(input("Enter the number of smart devices to generate: "))
devices = []

# loop to generate smart devices based on user input
for i in range(no_of_devices):
    generation_of_device = input("Do you want to generate a random smart device? (yes/no): ").strip().lower()

    match generation_of_device:
        case "yes" | "y":
            device = generate_random_device()
        case "no" | "n":
            device_type = input("Enter the type of smart device (SmartDevice, SmartLight, Thermostat): ").strip()
            device_id = input("Enter the device ID: ").strip()
            location = input("Enter the location of the device: ").strip()

            # Check for valid device type, device ID, and location
            if device_type not in SMART_DEVICES:
                print("Invalid device type. Please enter a valid device type.")
                continue

            if device_id == "":
                print("Device ID cannot be empty. Please enter a valid device ID.")
                continue

            if location == "":
                print("Location cannot be empty. Please enter a valid location.")
                continue

            match device_type:
                case "SmartLight":
                    brightness = int(input("Enter the brightness level (1-10): ").strip())
                    if brightness < 1 or brightness > 10:
                        print("Invalid brightness level. Please enter a value between 1 and 10.")
                        continue
                    device = SmartLight(device_id, location, True, brightness)
                case "Thermostat":
                    temperature = float(input("Enter the temperature (16.0-32.0): ").strip())
                    if temperature < 16.0 or temperature > 32.0:
                        print("Invalid temperature. Please enter a value between 16.0 and 32.0.")
                        continue
                    device = Thermostat(device_id, location, True, temperature)
                case "SmartDevice":
                    device = SmartDevice(device_id, location, True)
                case _:
                    print("Invalid device type. Please enter a valid device type.")
                    continue
        case _:
            print("Invalid input. Please enter 'yes' or 'no'.")
            continue

    # Final check
    if device is not None:
        devices.append(device)
        print(f"Device added: {device.get_status_report()}")
    else:
        print("Failed to create device. Please try again.")
        continue

display_devices(devices)
toggle_brightness(devices)
count_thermostats(devices)
print(f"\nHighest Thermostat Temperature: {find_highest_thermostat_temp(devices)}")

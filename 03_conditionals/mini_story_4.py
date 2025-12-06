device_status =input("Is the device on? (yes/no): ").strip().lower()
temperature = float(input("Enter the current temperature of the device: "))
if device_status == "active":
    if temperature > 75:
        print("Warning: The device is overheating!")
    else:
        print("The device is operating within normal temperature range.")

else:
    print("The device is off. Please turn it on to check the temperature.")        